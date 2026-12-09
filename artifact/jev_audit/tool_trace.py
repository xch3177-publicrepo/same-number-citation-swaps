"""Offline checks of a bounded arithmetic trace, without gold or semantic labels."""

from decimal import Context, Decimal, DecimalException, ROUND_HALF_UP, Underflow, localcontext
import json
import math
import re


PRECISION = 50
MAX_NUMERIC_STRING_LENGTH = 64
MAX_ABS_DECIMAL_EXPONENT = 100
OPERATIONS = ("add", "subtract", "multiply", "divide")
DECIMAL_TEXT = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")
SOURCE_NUMBER = re.compile(
    r"(?<![\w.,])[+-]?(?:[0-9]{1,3}(?:,[0-9]{3})+(?:\.[0-9]+)?"
    r"|[0-9]+(?:\.[0-9]+)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?(?![\w,]|\.[0-9])"
)


def _decimal(value):
    if not isinstance(value, str):
        raise ValueError("Number must be a decimal string")
    if len(value) > MAX_NUMERIC_STRING_LENGTH or not DECIMAL_TEXT.fullmatch(value):
        raise ValueError("Invalid or overlong decimal string; no numeric repair is applied")
    number = Decimal(value)
    if not number.is_finite():
        raise ValueError("Number must be finite")
    if abs(number.as_tuple().exponent) > MAX_ABS_DECIMAL_EXPONENT:
        raise ValueError("Decimal exponent exceeds the configured bound")
    if number and abs(number.adjusted()) > MAX_ABS_DECIMAL_EXPONENT:
        raise ValueError("Decimal magnitude exceeds the configured bound")
    return number


def _rounded(number, places):
    if not number.is_finite() or (number and abs(number.adjusted()) > MAX_ABS_DECIMAL_EXPONENT):
        raise ValueError("Result is nonfinite or outside the configured magnitude bound")
    # Formatting must not round a supplied finite coefficient merely because
    # it has more digits than the arithmetic context. All sizes remain bounded.
    formatting_precision = max(PRECISION, len(number.as_tuple().digits), number.adjusted() + 1 + places)
    with localcontext(Context(prec=formatting_precision, rounding=ROUND_HALF_UP)):
        result = number.quantize(Decimal(1).scaleb(-places))
    # Avoid giving a rounded negative zero a distinct answer identity.
    return format(abs(result) if result == 0 else result, f".{places}f")


def _reject_constant(value):
    raise ValueError(f"Nonstandard JSON constant: {value}")


def _finite_float(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("Nonfinite JSON number")
    return number


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def _schema_reasons(trace):
    """Mirror the saved response schema; additional fields are permitted."""
    reasons = []
    if trace.get("status") == "insufficient_evidence":
        if not isinstance(trace.get("reason"), str):
            reasons.append("reason must be a string")
        return reasons
    if trace.get("status") != "ok":
        reasons.append("status must be ok or insufficient_evidence")
    if trace.get("operation") not in OPERATIONS:
        reasons.append("operation must name an allowed operation")
    operands = trace.get("operands")
    if not isinstance(operands, list) or len(operands) != 2:
        reasons.append("operands must contain exactly two objects")
    if isinstance(operands, list):
        for index, operand in enumerate(operands):
            if not isinstance(operand, dict):
                reasons.append(f"operands[{index}] must be an object")
                continue
            for key in ("value", "source_pointer", "quote"):
                if not isinstance(operand.get(key), str):
                    reasons.append(f"operands[{index}].{key} must be a string")
    for key in ("model_numeric_answer", "output_unit", "justification"):
        if not isinstance(trace.get(key), str):
            reasons.append(f"{key} must be a string")
    return reasons


def _source_string(evidence, pointer):
    if not isinstance(pointer, str) or not pointer.startswith("/"):
        raise ValueError("Source pointer must be a nonempty JSON Pointer")
    if re.search(r"~(?![01])", pointer):
        raise ValueError("Source pointer has an invalid escape")
    node = evidence
    for raw_part in pointer[1:].split("/"):
        part = raw_part.replace("~1", "/").replace("~0", "~")
        if isinstance(node, dict) and part in node:
            node = node[part]
        elif isinstance(node, list) and re.fullmatch(r"0|[1-9][0-9]*", part):
            # Bound digit length before int conversion for malformed pointers.
            if len(part) > 10 or int(part) >= len(node):
                raise ValueError("Source array index is out of range")
            node = node[int(part)]
        else:
            raise ValueError("Source pointer does not resolve")
    if not isinstance(node, str):
        raise ValueError("Source pointer must resolve to a string")
    return node


def _mentions(source):
    for match in SOURCE_NUMBER.finditer(source):
        start, end = match.span()
        value = match.group().replace(",", "")
        # Preserve accounting negatives, including their parentheses in the
        # required quote span. This is source notation, not unit conversion.
        left = re.search(r"\(\s*[$£€]?\s*$", source[:start])
        right = re.match(r"\s*\)", source[end:])
        if left and right:
            value = "-" + value.lstrip("+-")
            start, end = left.start(), end + right.end()
        try:
            yield start, end, _decimal(value)
        except (ValueError, DecimalException):
            continue


def _source_check(index, operand, evidence):
    check = {"index": index, "pointer_resolves": False, "quote_matches": None,
             "operand_copied": None, "reasons": []}
    if not isinstance(operand, dict):
        check["reasons"].append("Operand is not an object")
        return check
    try:
        source = _source_string(evidence, operand.get("source_pointer"))
        check["pointer_resolves"] = True
    except ValueError as exc:
        check["reasons"].append(str(exc))
        return check
    quote = operand.get("quote")
    if not isinstance(quote, str) or not quote:
        check["reasons"].append("Quote must be a nonempty string")
        return check
    check["quote_matches"] = quote in source
    if not check["quote_matches"]:
        check["reasons"].append("Quote is not an exact substring of the cited source")
        return check
    try:
        number = _decimal(operand.get("value"))
    except (ValueError, DecimalException) as exc:
        check["reasons"].append(str(exc))
        return check
    spans = [(m.start(), m.start() + len(quote))
             for m in re.finditer(r"(?=" + re.escape(quote) + r")", source)]
    check["operand_copied"] = any(
        number == value and any(a <= start and end <= b for a, b in spans)
        for start, end, value in _mentions(source)
    )
    if not check["operand_copied"]:
        check["reasons"].append("No complete matching numerical mention occurs inside the quoted source span")
    return check


def analyze_trace(content: str, evidence: dict, decimal_places: int, requested_unit: str) -> dict:
    """Analyze one response without scoring gold or judging evidence semantics.

    Invalid model content is returned as data. Invalid caller configuration
    raises ValueError. Schema, source and unit flags never silently suppress
    otherwise usable numeric fields; explicit abstention suppresses both.
    """
    if not isinstance(evidence, dict) or not isinstance(requested_unit, str):
        raise ValueError("Evidence must be an object and requested_unit a string")
    if type(decimal_places) is not int or not 0 <= decimal_places <= MAX_ABS_DECIMAL_EXPONENT:
        raise ValueError("decimal_places must be an integer between 0 and 100")
    result = {
        "parsed_trace": None, "format_status": "invalid_json", "format_reason": None,
        "schema_status": "not_evaluated", "schema_reasons": [],
        "model_answer_status": "unavailable", "model_numeric_answer": None,
        "model_answer_reason": "No parsed JSON object",
        "execution_status": "unavailable", "executed_answer": None,
        "execution_reason": "No parsed JSON object",
        "source_checks": [], "source_alignment_status": "unavailable",
        "unit_check": {"requested": requested_unit, "reported": None,
                       "literal_match": None, "status": "missing"},
        "semantic_support": "not_assessed",
    }
    try:
        if not isinstance(content, str):
            raise ValueError("Response content must be a string")
        trace = json.loads(content, parse_constant=_reject_constant,
                           parse_float=_finite_float, object_pairs_hook=_unique_object)
    except (ValueError, TypeError, RecursionError) as exc:
        result["format_reason"] = str(exc)
        return result
    result["parsed_trace"] = trace
    if not isinstance(trace, dict):
        result["format_status"] = "not_object"
        result["format_reason"] = "Top-level JSON value must be an object"
        return result
    result["format_status"] = "valid_object"
    result["schema_reasons"] = _schema_reasons(trace)
    result["schema_status"] = "invalid" if result["schema_reasons"] else "valid"
    if isinstance(trace.get("output_unit"), str):
        matches = trace["output_unit"] == requested_unit
        result["unit_check"].update(reported=trace["output_unit"], literal_match=matches,
                                    status="matches" if matches else "differs")
    operands = trace.get("operands")
    if isinstance(operands, list):
        result["source_checks"] = [_source_check(i, x, evidence) for i, x in enumerate(operands)]
        if len(operands) == 2:
            matched = all(c["pointer_resolves"] and c["quote_matches"] and c["operand_copied"]
                          for c in result["source_checks"])
            result["source_alignment_status"] = "matched" if matched else "not_matched"
    if trace.get("status") == "insufficient_evidence":
        result.update(model_answer_status="abstained", execution_status="abstained",
                      model_answer_reason="Explicit insufficient_evidence response",
                      execution_reason="Explicit insufficient_evidence response")
        return result
    try:
        result["model_numeric_answer"] = _rounded(_decimal(trace.get("model_numeric_answer")), decimal_places)
        result.update(model_answer_status="available", model_answer_reason=None)
    except (ValueError, DecimalException) as exc:
        result["model_answer_reason"] = str(exc)
    try:
        operation = trace.get("operation")
        if operation not in OPERATIONS:
            raise ValueError("Operation is not allowed")
        if not isinstance(operands, list) or len(operands) != 2 or not all(isinstance(x, dict) for x in operands):
            raise ValueError("Execution requires exactly two operand objects")
        left, right = (_decimal(x.get("value")) for x in operands)
        with localcontext(Context(prec=PRECISION, rounding=ROUND_HALF_UP,
                                  Emax=MAX_ABS_DECIMAL_EXPONENT,
                                  Emin=-MAX_ABS_DECIMAL_EXPONENT)) as context:
            context.traps[Underflow] = True
            if operation == "add":
                number = left + right
            elif operation == "subtract":
                number = left - right
            elif operation == "multiply":
                number = left * right
            else:
                if right == 0:
                    raise ValueError("Division by zero")
                number = left / right
            result["executed_answer"] = _rounded(number, decimal_places)
        result.update(execution_status="available", execution_reason=None)
    except (ValueError, DecimalException) as exc:
        result["execution_reason"] = str(exc)
    return result
