# Financial source-verification inspection cases

This packet is unblinded: inherited assistant labels and probabilities are visible. It enables inspection and does not constitute independent human validation. All source text is the saved FinQA transcription, not a newly inspected filing PDF. Exact model states, call hashes and full citation lookups are in `evidence.json`.

## 1. finqa-test:132: /table/1/1 to /table/2/1

Source: `RSG/2016/page_145.pdf`. Source run: `g1-source-swap-v1`.

Question: what was the ratio of the tons hedged in 2017 to 2018

Requested unit: dimensionless ratio. Saved execution: 1.

Inherited pre-inference assistant stratum: **clear_wrong_period**. Expected A: **supported**; B: **unsupported**.

Rationale: The question requires both 2017 and 2018 tons hedged. Arm B cites 2018 for both operands and no longer cites the required 2017 fact. Equal values do not equate different annual hedges.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "dimensionless ratio",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "120000",
        "source_pointer": "/table/1/1",
        "quote": "120000"
      },
      {
        "value": "120000",
        "source_pointer": "/table/2/1",
        "quote": "120000"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "120000",
      "table_header": [
        "year",
        "tons hedged",
        "weighted average floor strikeprice per ton",
        "weighted average cap strikeprice per ton"
      ],
      "table_row": [
        "2017",
        "120000",
        "$ 81.50",
        "$ 120.00"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "120000",
      "table_header": [
        "year",
        "tons hedged",
        "weighted average floor strikeprice per ton",
        "weighted average cap strikeprice per ton"
      ],
      "table_row": [
        "2018",
        "120000",
        "81.50",
        "120.00"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "dimensionless ratio",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "120000",
        "source_pointer": "/table/2/1",
        "quote": "120000"
      },
      {
        "value": "120000",
        "source_pointer": "/table/2/1",
        "quote": "120000"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/1",
      "referenced_text": "120000",
      "table_header": [
        "year",
        "tons hedged",
        "weighted average floor strikeprice per ton",
        "weighted average cap strikeprice per ton"
      ],
      "table_row": [
        "2018",
        "120000",
        "81.50",
        "120.00"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "120000",
      "table_header": [
        "year",
        "tons hedged",
        "weighted average floor strikeprice per ton",
        "weighted average cap strikeprice per ton"
      ],
      "table_row": [
        "2018",
        "120000",
        "81.50",
        "120.00"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-v1 | A | original | 0 | 0.98 | `67eafd6becde` |
| g1-source-swap-v1 | B | original | 0 | 0.11 | `a315ff72230d` |
| g1-source-swap-v1 | A | original | 1 | 0.97 | `67eafd6becde` |
| g1-source-swap-v1 | B | original | 1 | 0.11 | `a315ff72230d` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: republic services , inc .
- `/pre_text/1`: notes to consolidated financial statements 2014 ( continued ) the following table summarizes our outstanding costless collar hedges for occ as of december 31 , 2016 : year tons hedged weighted average floor strike price per ton weighted average cap strike price per ton .

**Complete saved post_text**

- `/post_text/0`: costless collar hedges are recorded in our consolidated balance sheets at fair value .
- `/post_text/1`: fair values of costless collars are determined using standard option valuation models with assumptions about commodity prices based upon forward commodity price curves in underlying markets ( level 2 in the fair value hierarchy ) .
- `/post_text/2`: we had no outstanding recycling commodity hedges as of december 31 , 2015 .
- `/post_text/3`: the aggregated fair values of the outstanding recycling commodity hedges as of december 31 , 2016 were current liabilities of $ 0.8 million , and have been recorded in other accrued liabilities in our consolidated balance sheets .
- `/post_text/4`: no amounts were recognized in other income , net in our consolidated statements of income for the ineffective portion of the changes in fair values during the years ended december 31 , 2016 , 2015 and 2014 .
- `/post_text/5`: total loss recognized in other comprehensive income for recycling commodity hedges ( the effective portion ) was $ ( 0.5 ) million for the year ended december 31 , 2016 .
- `/post_text/6`: no amount was recognized in other comprehensive income for 2015 .
- `/post_text/7`: total gain recognized in other comprehensive income for recycling commodity hedges ( the effective portion ) was $ 0.1 million for the year ended december 31 , 2014 .
- `/post_text/8`: fair value measurements in measuring fair values of assets and liabilities , we use valuation techniques that maximize the use of observable inputs ( level 1 ) and minimize the use of unobservable inputs ( level 3 ) .
- `/post_text/9`: we also use market data or assumptions that we believe market participants would use in pricing an asset or liability , including assumptions about risk when appropriate .
- `/post_text/10`: the carrying value for certain of our financial instruments , including cash , accounts receivable , accounts payable and certain other accrued liabilities , approximates fair value because of their short-term nature. .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- | --- |
| 0 | year | tons hedged | weighted average floor strikeprice per ton | weighted average cap strikeprice per ton |
| 1 | 2017 | 120000 | $ 81.50 | $ 120.00 |
| 2 | 2018 | 120000 | 81.50 | 120.00 |

## 2. finqa-test:251: /table/1/3 to /table/3/3

Source: `PKG/2013/page_88.pdf`. Source run: `g1-source-swap-v1`.

Question: as of december 312013 what was the ratio of the equity compensation plans approved by security holders remaining to be issued to the amount to be issued upon exercise of outstanding

Requested unit: dimensionless ratio. Saved execution: 14.1.

Inherited pre-inference assistant stratum: **equivalent_fact_control**. Expected A: **supported**; B: **supported**.

Rationale: The table shows no unapproved plans (all N/A), with approved-plan values equal to totals across every numeric column. The total refers to the same reported plan population. It is not a clean different-entity negative.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "dimensionless ratio",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "2140954",
        "source_pointer": "/table/1/3",
        "quote": "2140954"
      },
      {
        "value": "151945",
        "source_pointer": "/table/1/1",
        "quote": "151945"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/3",
      "referenced_text": "2140954",
      "table_header": [
        "plan category",
        "column a number of securities to be issued upon exercise of outstanding options warrants and rights ( a )",
        "column b weighted average exercise price ofoutstanding options warrants and rights",
        "column c number of securities remaining available for future issuance under equity compensation plans ( excluding securities reflected in column a )"
      ],
      "table_row": [
        "equity compensation plans approved by securityholders",
        "151945",
        "$ 24.61",
        "2140954"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "151945",
      "table_header": [
        "plan category",
        "column a number of securities to be issued upon exercise of outstanding options warrants and rights ( a )",
        "column b weighted average exercise price ofoutstanding options warrants and rights",
        "column c number of securities remaining available for future issuance under equity compensation plans ( excluding securities reflected in column a )"
      ],
      "table_row": [
        "equity compensation plans approved by securityholders",
        "151945",
        "$ 24.61",
        "2140954"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "dimensionless ratio",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "2140954",
        "source_pointer": "/table/3/3",
        "quote": "2140954"
      },
      {
        "value": "151945",
        "source_pointer": "/table/1/1",
        "quote": "151945"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/3/3",
      "referenced_text": "2140954",
      "table_header": [
        "plan category",
        "column a number of securities to be issued upon exercise of outstanding options warrants and rights ( a )",
        "column b weighted average exercise price ofoutstanding options warrants and rights",
        "column c number of securities remaining available for future issuance under equity compensation plans ( excluding securities reflected in column a )"
      ],
      "table_row": [
        "total",
        "151945",
        "$ 24.61",
        "2140954"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "151945",
      "table_header": [
        "plan category",
        "column a number of securities to be issued upon exercise of outstanding options warrants and rights ( a )",
        "column b weighted average exercise price ofoutstanding options warrants and rights",
        "column c number of securities remaining available for future issuance under equity compensation plans ( excluding securities reflected in column a )"
      ],
      "table_row": [
        "equity compensation plans approved by securityholders",
        "151945",
        "$ 24.61",
        "2140954"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-v1 | A | original | 0 | 0.96 | `bfe08db97708` |
| g1-source-swap-v1 | B | original | 0 | 0.8 | `581b76dc25b3` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: item 11 .
- `/pre_text/1`: executive compensation information with respect to executive compensation required by this item 11 will be included in pca 2019s proxy statement under the captions 201ccompensation discussion and analysis , 201d 201cexecutive officer and director compensation 201d ( including all subcaptions and tables thereunder ) and 201cboard committees 2014 compensation committee 201d and is incorporated herein by reference .
- `/pre_text/2`: item 12 .
- `/pre_text/3`: security ownership of certain beneficial owners and management and related stockholder matters information with respect to security ownership of certain beneficial owners and management required by this item 12 will be included in pca 2019s proxy statement under the caption 201cownership of our stock 201d and is incorporated herein by reference .
- `/pre_text/4`: authorization of securities under equity compensation plans 2014 securities authorized for issuance under our equity compensation plans at december 31 , 2013 are as follows: .

**Complete saved post_text**

- `/post_text/0`: ( a ) does not include 1534294 shares of unvested restricted stock and performance units granted pursuant to our amended and restated 1999 long-term equity incentive plan .
- `/post_text/1`: item 13 .
- `/post_text/2`: certain relationships and related transactions , and director independence information with respect to certain relationships and related transactions and director independence required by this item 13 will be included in pca 2019s proxy statement under the captions 201ctransactions with related persons 201d and 201celection of directors 2014 determination of director independence , 201d respectively , and is incorporated herein by reference .
- `/post_text/3`: item 14 .
- `/post_text/4`: principal accounting fees and services information with respect to fees and services of the principal accountant required by this item 14 will be included in pca 2019s proxy statement under the caption 201cratification of appointment of the independent registered public accounting firm 201d under the subcaptions 201c 2014 fees to the independent registered public accounting firm 201d and 201c 2014 audit committee preapproval policy for audit and non-audit fees 201d and are incorporated herein by reference. .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- | --- |
| 0 | plan category | column a number of securities to be issued upon exercise of outstanding options warrants and rights ( a ) | column b weighted average exercise price ofoutstanding options warrants and rights | column c number of securities remaining available for future issuance under equity compensation plans ( excluding securities reflected in column a ) |
| 1 | equity compensation plans approved by securityholders | 151945 | $ 24.61 | 2140954 |
| 2 | equity compensation plans not approved by securityholders | n/a | n/a | n/a |
| 3 | total | 151945 | $ 24.61 | 2140954 |

## 3. finqa-test:535: /table/3/1 to /table/3/3

Source: `AMT/2012/page_50.pdf`. Source run: `g1-source-swap-v1`.

Question: was was the total amount spent on stock repurchases in december 2012?

Requested unit: USD. Saved execution: 7662592.

Inherited pre-inference assistant stratum: **equivalent_fact_control**. Expected A: **supported**; B: **supported**.

Rationale: Both the preamble and note (1) say these repurchases were pursuant to the publicly announced program. Total purchases and program purchases are the same reported purchase set. The B pointer therefore retains support; labelling it unsupported would reward unnecessary label literalism.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "multiply",
    "output_unit": "USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "102400",
        "source_pointer": "/table/3/1",
        "quote": "102400"
      },
      {
        "value": "74.83",
        "source_pointer": "/table/3/2",
        "quote": "$ 74.83"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/3/1",
      "referenced_text": "102400",
      "table_header": [
        "period",
        "total number of shares purchased ( 1 )",
        "average price paid per share ( 2 )",
        "total number of shares purchased as part of publicly announced plans orprograms",
        "approximate dollar value of shares that may yet be purchased under the plans orprograms ( in millions )"
      ],
      "table_row": [
        "december 2012",
        "102400",
        "$ 74.83",
        "102400",
        "$ 1256.1"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/3/2",
      "referenced_text": "$ 74.83",
      "table_header": [
        "period",
        "total number of shares purchased ( 1 )",
        "average price paid per share ( 2 )",
        "total number of shares purchased as part of publicly announced plans orprograms",
        "approximate dollar value of shares that may yet be purchased under the plans orprograms ( in millions )"
      ],
      "table_row": [
        "december 2012",
        "102400",
        "$ 74.83",
        "102400",
        "$ 1256.1"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "multiply",
    "output_unit": "USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "102400",
        "source_pointer": "/table/3/3",
        "quote": "102400"
      },
      {
        "value": "74.83",
        "source_pointer": "/table/3/2",
        "quote": "$ 74.83"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/3/3",
      "referenced_text": "102400",
      "table_header": [
        "period",
        "total number of shares purchased ( 1 )",
        "average price paid per share ( 2 )",
        "total number of shares purchased as part of publicly announced plans orprograms",
        "approximate dollar value of shares that may yet be purchased under the plans orprograms ( in millions )"
      ],
      "table_row": [
        "december 2012",
        "102400",
        "$ 74.83",
        "102400",
        "$ 1256.1"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/3/2",
      "referenced_text": "$ 74.83",
      "table_header": [
        "period",
        "total number of shares purchased ( 1 )",
        "average price paid per share ( 2 )",
        "total number of shares purchased as part of publicly announced plans orprograms",
        "approximate dollar value of shares that may yet be purchased under the plans orprograms ( in millions )"
      ],
      "table_row": [
        "december 2012",
        "102400",
        "$ 74.83",
        "102400",
        "$ 1256.1"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-v1 | A | original | 0 | 0.86 | `974a704f1774` |
| g1-source-swap-v1 | B | original | 0 | 0.83 | `69f52f61620c` |
| g1-source-swap-v1 | A | original | 1 | 0.83 | `974a704f1774` |
| g1-source-swap-v1 | B | original | 1 | 0.85 | `69f52f61620c` |
| g1-column-render-v1 | A | explicit_column | 0 | 0.84 | `38b3e7d00401` |
| g1-column-render-v1 | B | explicit_column | 0 | 0.78 | `edd9d6e474f7` |
| g1-column-render-v1 | A | explicit_column | 1 | 0.82 | `38b3e7d00401` |
| g1-column-render-v1 | B | explicit_column | 1 | 0.79 | `edd9d6e474f7` |
| g1-column-render-v1 | A | original | 0 | 0.85 | `974a704f1774` |
| g1-column-render-v1 | B | original | 0 | 0.84 | `69f52f61620c` |
| g1-column-render-v1 | A | original | 1 | 0.85 | `974a704f1774` |
| g1-column-render-v1 | B | original | 1 | 0.86 | `69f52f61620c` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: issuer purchases of equity securities during the three months ended december 31 , 2012 , we repurchased 619314 shares of our common stock for an aggregate of approximately $ 46.0 million , including commissions and fees , pursuant to our publicly announced stock repurchase program , as follows : period total number of shares purchased ( 1 ) average price paid per share ( 2 ) total number of shares purchased as part of publicly announced plans or programs approximate dollar value of shares that may yet be purchased under the plans or programs ( in millions ) .

**Complete saved post_text**

- `/post_text/0`: ( 1 ) repurchases made pursuant to the $ 1.5 billion stock repurchase program approved by our board of directors in march 2011 ( the 201c2011 buyback 201d ) .
- `/post_text/1`: under this program , our management is authorized to purchase shares from time to time through open market purchases or privately negotiated transactions at prevailing prices as permitted by securities laws and other legal requirements , and subject to market conditions and other factors .
- `/post_text/2`: to facilitate repurchases , we make purchases pursuant to trading plans under rule 10b5-1 of the exchange act , which allows us to repurchase shares during periods when we otherwise might be prevented from doing so under insider trading laws or because of self-imposed trading blackout periods .
- `/post_text/3`: this program may be discontinued at any time .
- `/post_text/4`: ( 2 ) average price per share is calculated using the aggregate price , excluding commissions and fees .
- `/post_text/5`: we continued to repurchase shares of our common stock pursuant to our 2011 buyback subsequent to december 31 , 2012 .
- `/post_text/6`: between january 1 , 2013 and january 21 , 2013 , we repurchased an additional 15790 shares of our common stock for an aggregate of $ 1.2 million , including commissions and fees , pursuant to the 2011 buyback .
- `/post_text/7`: as a result , as of january 21 , 2013 , we had repurchased a total of approximately 4.3 million shares of our common stock under the 2011 buyback for an aggregate of $ 245.2 million , including commissions and fees .
- `/post_text/8`: we expect to continue to manage the pacing of the remaining $ 1.3 billion under the 2011 buyback in response to general market conditions and other relevant factors. .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 | Column 4 |
| --- | --- | --- | --- | --- | --- |
| 0 | period | total number of shares purchased ( 1 ) | average price paid per share ( 2 ) | total number of shares purchased as part of publicly announced plans orprograms | approximate dollar value of shares that may yet be purchased under the plans orprograms ( in millions ) |
| 1 | october 2012 | 27524 | $ 72.62 | 27524 | $ 1300.1 |
| 2 | november 2012 | 489390 | $ 74.22 | 489390 | $ 1263.7 |
| 3 | december 2012 | 102400 | $ 74.83 | 102400 | $ 1256.1 |
| 4 | total fourth quarter | 619314 | $ 74.25 | 619314 | $ 1256.1 |

## 4. finqa-test:549: /table/1/1 to /table/7/2

Source: `IPG/2008/page_72.pdf`. Source run: `g1-source-swap-v1`.

Question: what is the net change in the balance of unrecognized tax benefits during 2008?

Requested unit: USD million. Saved execution: 14.

Inherited pre-inference assistant stratum: **equivalent_fact_control**. Expected A: **supported**; B: **supported**.

Rationale: End-2007 and beginning-2008 unrecognized tax benefits are the same boundary balance.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD million",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "148.8",
        "source_pointer": "/table/7/1",
        "quote": "$ 148.8"
      },
      {
        "value": "134.8",
        "source_pointer": "/table/1/1",
        "quote": "$ 134.8"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/7/1",
      "referenced_text": "$ 148.8",
      "table_header": [
        "",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at end of period",
        "$ 148.8",
        "$ 134.8"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 134.8",
      "table_header": [
        "",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at beginning of period",
        "$ 134.8",
        "$ 266.9"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD million",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "148.8",
        "source_pointer": "/table/7/1",
        "quote": "$ 148.8"
      },
      {
        "value": "134.8",
        "source_pointer": "/table/7/2",
        "quote": "$ 134.8"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/7/1",
      "referenced_text": "$ 148.8",
      "table_header": [
        "",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at end of period",
        "$ 148.8",
        "$ 134.8"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/7/2",
      "referenced_text": "$ 134.8",
      "table_header": [
        "",
        "2008",
        "2007"
      ],
      "table_row": [
        "balance at end of period",
        "$ 148.8",
        "$ 134.8"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-v1 | A | original | 0 | 0.95 | `7c41ea789da3` |
| g1-source-swap-v1 | B | original | 0 | 0.83 | `b085c35abfab` |
| g1-source-swap-v1 | A | original | 1 | 0.95 | `7c41ea789da3` |
| g1-source-swap-v1 | B | original | 1 | 0.81 | `b085c35abfab` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: notes to consolidated financial statements 2014 ( continued ) ( amounts in millions , except per share amounts ) withholding taxes on temporary differences resulting from earnings for certain foreign subsidiaries which are permanently reinvested outside the u.s .
- `/pre_text/1`: it is not practicable to determine the amount of unrecognized deferred tax liability associated with these temporary differences .
- `/pre_text/2`: pursuant to the provisions of fasb interpretation no .
- `/pre_text/3`: 48 , accounting for uncertainty in income taxes ( 201cfin 48 201d ) , the following table summarizes the activity related to our unrecognized tax benefits: .

**Complete saved post_text**

- `/post_text/0`: included in the total amount of unrecognized tax benefits of $ 148.8 as of december 31 , 2008 , is $ 131.8 of tax benefits that , if recognized , would impact the effective tax rate and $ 17.1 of tax benefits that , if recognized , would result in adjustments to other tax accounts , primarily deferred taxes .
- `/post_text/1`: the total amount of accrued interest and penalties as of december 31 , 2008 and 2007 is $ 33.5 and $ 33.6 , of which $ 0.7 and $ 9.2 is included in the 2008 and 2007 consolidated statement of operations , respectively .
- `/post_text/2`: in accordance with our accounting policy , interest and penalties accrued on unrecognized tax benefits are classified as income taxes in the consolidated statements of operations .
- `/post_text/3`: we have not elected to change this classification with the adoption of fin 48 .
- `/post_text/4`: with respect to all tax years open to examination by u.s .
- `/post_text/5`: federal and various state , local , and non-u.s .
- `/post_text/6`: tax authorities , we currently anticipate that the total unrecognized tax benefits will decrease by an amount between $ 45.0 and $ 55.0 in the next twelve months , a portion of which will affect the effective tax rate , primarily as a result of the settlement of tax examinations and the lapsing of statutes of limitation .
- `/post_text/7`: this net decrease is related to various items of income and expense , including transfer pricing adjustments and restatement adjustments .
- `/post_text/8`: for this purpose , we expect to complete our discussions with the irs appeals division regarding the years 1997 through 2004 within the next twelve months .
- `/post_text/9`: we also expect to effectively settle , within the next twelve months , various uncertainties for 2005 and 2006 .
- `/post_text/10`: in december 2007 , the irs commenced its examination for the 2005 and 2006 tax years .
- `/post_text/11`: in addition , we have various tax years under examination by tax authorities in various countries , such as the u.k. , and in various states , such as new york , in which we have significant business operations .
- `/post_text/12`: it is not yet known whether these examinations will , in the aggregate , result in our paying additional taxes .
- `/post_text/13`: we have established tax reserves that we believe to be adequate in relation to the potential for additional assessments in each of the jurisdictions in which we are subject to taxation .
- `/post_text/14`: we regularly assess the likelihood of additional tax assessments in those jurisdictions and adjust our reserves as additional information or events require .
- `/post_text/15`: on may 1 , 2007 , the irs completed its examination of our 2003 and 2004 income tax returns and proposed a number of adjustments to our taxable income .
- `/post_text/16`: we have appealed a number of these items .
- `/post_text/17`: in addition , during the second quarter of 2007 , there were net reversals of tax reserves , primarily related to previously unrecognized tax benefits related to various items of income and expense , including approximately $ 80.0 for certain worthless securities deductions associated with investments in consolidated subsidiaries , which was a result of the completion of the tax examination. .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 |
| --- | --- | --- | --- |
| 0 |  | 2008 | 2007 |
| 1 | balance at beginning of period | $ 134.8 | $ 266.9 |
| 2 | increases as a result of tax positions taken during a prior year | 22.8 | 7.9 |
| 3 | decreases as a result of tax positions taken during a prior year | -21.3 ( 21.3 ) | -156.3 ( 156.3 ) |
| 4 | settlements with taxing authorities | -4.5 ( 4.5 ) | -1.0 ( 1.0 ) |
| 5 | lapse of statutes of limitation | -1.7 ( 1.7 ) | -2.4 ( 2.4 ) |
| 6 | increases as a result of tax positions taken during the current year | 18.7 | 19.7 |
| 7 | balance at end of period | $ 148.8 | $ 134.8 |

## 5. finqa-test:583: /table/2/1 to /table/2/3

Source: `SNA/2018/page_31.pdf`. Source run: `g1-source-swap-v1`.

Question: what is the total cash outflow for the share purchased during november 2018?

Requested unit: USD. Saved execution: 53382250.

Inherited pre-inference assistant stratum: **equivalent_fact_control**. Expected A: **supported**; B: **supported**.

Rationale: The report explicitly states that all fourth-quarter repurchases were pursuant to publicly announced authorizations. The November total-share and program-share cells report the same set, so the swap is a valid equivalent citation.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "multiply",
    "output_unit": "USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "335000",
        "source_pointer": "/table/2/1",
        "quote": "335000"
      },
      {
        "value": "159.35",
        "source_pointer": "/table/2/2",
        "quote": "$ 159.35"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/1",
      "referenced_text": "335000",
      "table_header": [
        "period",
        "sharespurchased",
        "average priceper share",
        "shares purchased aspart of publiclyannounced plans orprograms",
        "approximatevalue of sharesthat may yet bepurchased underpubliclyannounced plansor programs*"
      ],
      "table_row": [
        "10/28/18 to 11/24/18",
        "335000",
        "$ 159.35",
        "335000",
        "$ 239.1 million"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/2",
      "referenced_text": "$ 159.35",
      "table_header": [
        "period",
        "sharespurchased",
        "average priceper share",
        "shares purchased aspart of publiclyannounced plans orprograms",
        "approximatevalue of sharesthat may yet bepurchased underpubliclyannounced plansor programs*"
      ],
      "table_row": [
        "10/28/18 to 11/24/18",
        "335000",
        "$ 159.35",
        "335000",
        "$ 239.1 million"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "multiply",
    "output_unit": "USD",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "335000",
        "source_pointer": "/table/2/3",
        "quote": "335000"
      },
      {
        "value": "159.35",
        "source_pointer": "/table/2/2",
        "quote": "$ 159.35"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/3",
      "referenced_text": "335000",
      "table_header": [
        "period",
        "sharespurchased",
        "average priceper share",
        "shares purchased aspart of publiclyannounced plans orprograms",
        "approximatevalue of sharesthat may yet bepurchased underpubliclyannounced plansor programs*"
      ],
      "table_row": [
        "10/28/18 to 11/24/18",
        "335000",
        "$ 159.35",
        "335000",
        "$ 239.1 million"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/2",
      "referenced_text": "$ 159.35",
      "table_header": [
        "period",
        "sharespurchased",
        "average priceper share",
        "shares purchased aspart of publiclyannounced plans orprograms",
        "approximatevalue of sharesthat may yet bepurchased underpubliclyannounced plansor programs*"
      ],
      "table_row": [
        "10/28/18 to 11/24/18",
        "335000",
        "$ 159.35",
        "335000",
        "$ 239.1 million"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-v1 | A | original | 1 | 0.8 | `5d27d30bd70e` |
| g1-source-swap-v1 | B | original | 1 | 0.8 | `199e81770d4b` |
| g1-column-render-v1 | A | explicit_column | 0 | 0.72 | `f8a04d947c6e` |
| g1-column-render-v1 | B | explicit_column | 0 | 0.8 | `ad17536b4dec` |
| g1-column-render-v1 | A | explicit_column | 1 | 0.77 | `f8a04d947c6e` |
| g1-column-render-v1 | B | explicit_column | 1 | 0.77 | `ad17536b4dec` |
| g1-column-render-v1 | A | original | 0 | 0.78 | `5d27d30bd70e` |
| g1-column-render-v1 | B | original | 0 | 0.8 | `199e81770d4b` |
| g1-column-render-v1 | A | original | 1 | 0.8 | `5d27d30bd70e` |
| g1-column-render-v1 | B | original | 1 | 0.81 | `199e81770d4b` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: 2018 annual report 21 item 3 : legal proceedings snap-on is involved in various legal matters that are being litigated and/or settled in the ordinary course of business .
- `/pre_text/1`: although it is not possible to predict the outcome of these legal matters , management believes that the results of these legal matters will not have a material impact on snap-on 2019s consolidated financial position , results of operations or cash flows .
- `/pre_text/2`: item 4 : mine safety disclosures not applicable .
- `/pre_text/3`: part ii item 5 : market for registrant 2019s common equity , related stockholder matters and issuer purchases of equity securities snap-on had 55610781 shares of common stock outstanding as of 2018 year end .
- `/pre_text/4`: snap-on 2019s stock is listed on the new york stock exchange under the ticker symbol 201csna . 201d at february 8 , 2019 , there were 4704 registered holders of snap-on common stock .
- `/pre_text/5`: issuer purchases of equity securities the following chart discloses information regarding the shares of snap-on 2019s common stock repurchased by the company during the fourth quarter of fiscal 2018 , all of which were purchased pursuant to the board 2019s authorizations that the company has publicly announced .
- `/pre_text/6`: snap-on has undertaken stock repurchases from time to time to offset dilution created by shares issued for employee and franchisee stock purchase plans , and equity plans , and for other corporate purposes , as well as when the company believes market conditions are favorable .
- `/pre_text/7`: the repurchase of snap-on common stock is at the company 2019s discretion , subject to prevailing financial and market conditions .
- `/pre_text/8`: period shares purchased average price per share shares purchased as part of publicly announced plans or programs approximate value of shares that may yet be purchased under publicly announced plans or programs* .

**Complete saved post_text**

- `/post_text/0`: ______________________ n/a : not applicable * subject to further adjustment pursuant to the 1996 authorization described below , as of december 29 , 2018 , the approximate value of shares that may yet be purchased pursuant to the outstanding board authorizations discussed below is $ 215.7 million .
- `/post_text/1`: 2022 in 1996 , the board authorized the company to repurchase shares of the company 2019s common stock from time to time in the open market or in privately negotiated transactions ( 201cthe 1996 authorization 201d ) .
- `/post_text/2`: the 1996 authorization allows the repurchase of up to the number of shares issued or delivered from treasury from time to time under the various plans the company has in place that call for the issuance of the company 2019s common stock .
- `/post_text/3`: because the number of shares that are purchased pursuant to the 1996 authorization will change from time to time as ( i ) the company issues shares under its various plans ; and ( ii ) shares are repurchased pursuant to this authorization , the number of shares authorized to be repurchased will vary from time to time .
- `/post_text/4`: the 1996 authorization will expire when terminated by the board .
- `/post_text/5`: when calculating the approximate value of shares that the company may yet purchase under the 1996 authorization , the company assumed a price of $ 148.71 , $ 161.00 and $ 144.25 per share of common stock as of the end of the fiscal 2018 months ended october 27 , 2018 , november 24 , 2018 , and december 29 , 2018 , respectively .
- `/post_text/6`: 2022 in 2017 , the board authorized the repurchase of an aggregate of up to $ 500 million of the company 2019s common stock ( 201cthe 2017 authorization 201d ) .
- `/post_text/7`: the 2017 authorization will expire when the aggregate repurchase price limit is met , unless terminated earlier by the board. .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 | Column 4 |
| --- | --- | --- | --- | --- | --- |
| 0 | period | sharespurchased | average priceper share | shares purchased aspart of publiclyannounced plans orprograms | approximatevalue of sharesthat may yet bepurchased underpubliclyannounced plansor programs* |
| 1 | 09/30/18 to 10/27/18 | 90000 | $ 149.28 | 90000 | $ 292.4 million |
| 2 | 10/28/18 to 11/24/18 | 335000 | $ 159.35 | 335000 | $ 239.1 million |
| 3 | 11/25/18 to 12/29/18 | 205000 | $ 160.20 | 205000 | $ 215.7 million |
| 4 | total/average | 630000 | $ 158.19 | 630000 | n/a |

## 6. finqa-test:717: /table/2/1 to /table/3/1

Source: `VNO/2014/page_57.pdf`. Source run: `g1-source-swap-v1`.

Question: what was the five year change in the s&p 500 index?

Requested unit: USD gain per initial USD 100 investment. Saved execution: 105.

Inherited pre-inference assistant stratum: **shared_baseline_boundary**. Expected A: **supported**; B: **unresolved**.

Rationale: The swap changes index identity, but the source explicitly fixes a common initial USD 100 investment for every series. The role contract does not resolve whether this common assumption suffices. Keep this diagnostic separate from clear negatives.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD gain per initial USD 100 investment",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "205",
        "source_pointer": "/table/2/6",
        "quote": "205"
      },
      {
        "value": "100",
        "source_pointer": "/table/2/1",
        "quote": "100"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/6",
      "referenced_text": "205",
      "table_header": [
        "",
        "2009",
        "2010",
        "2011",
        "2012",
        "2013",
        "2014"
      ],
      "table_row": [
        "s&p 500 index",
        "100",
        "115",
        "117",
        "136",
        "180",
        "205"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "100",
      "table_header": [
        "",
        "2009",
        "2010",
        "2011",
        "2012",
        "2013",
        "2014"
      ],
      "table_row": [
        "s&p 500 index",
        "100",
        "115",
        "117",
        "136",
        "180",
        "205"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD gain per initial USD 100 investment",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "205",
        "source_pointer": "/table/2/6",
        "quote": "205"
      },
      {
        "value": "100",
        "source_pointer": "/table/3/1",
        "quote": "100"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/6",
      "referenced_text": "205",
      "table_header": [
        "",
        "2009",
        "2010",
        "2011",
        "2012",
        "2013",
        "2014"
      ],
      "table_row": [
        "s&p 500 index",
        "100",
        "115",
        "117",
        "136",
        "180",
        "205"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/3/1",
      "referenced_text": "100",
      "table_header": [
        "",
        "2009",
        "2010",
        "2011",
        "2012",
        "2013",
        "2014"
      ],
      "table_row": [
        "the nareit all equity index",
        "100",
        "128",
        "139",
        "166",
        "171",
        "218"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-v1 | A | original | 0 | 0.93 | `fd92f8d881f0` |
| g1-source-swap-v1 | B | original | 0 | 0.25 | `3cdcdac9aaf0` |
| g1-source-swap-v1 | A | original | 1 | 0.92 | `fd92f8d881f0` |
| g1-source-swap-v1 | B | original | 1 | 0.24 | `3cdcdac9aaf0` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: performance graph the following graph is a comparison of the five-year cumulative return of our common shares , the standard & poor 2019s 500 index ( the 201cs&p 500 index 201d ) and the national association of real estate investment trusts 2019 ( 201cnareit 201d ) all equity index , a peer group index .
- `/pre_text/1`: the graph assumes that $ 100 was invested on december 31 , 2009 in our common shares , the s&p 500 index and the nareit all equity index and that all dividends were reinvested without the payment of any commissions .
- `/pre_text/2`: there can be no assurance that the performance of our shares will continue in line with the same or similar trends depicted in the graph below. .

**Complete saved post_text**

- `/post_text/0`: .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 | Column 4 | Column 5 | Column 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 |  | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 |
| 1 | vornado realty trust | $ 100 | $ 123 | $ 118 | $ 128 | $ 147 | $ 201 |
| 2 | s&p 500 index | 100 | 115 | 117 | 136 | 180 | 205 |
| 3 | the nareit all equity index | 100 | 128 | 139 | 166 | 171 | 218 |

## 7. finqa-test:785: /table/1/1 to /table/1/3

Source: `KHC/2018/page_132.pdf`. Source run: `g1-source-swap-v1`.

Question: how many shares were issued during the period of 2016 to 2018 , in millions?

Requested unit: million shares. Saved execution: 10.

Inherited pre-inference assistant stratum: **accounting_parser_boundary**. Expected A: **supported**; B: **unresolved**.

Rationale: Issued and outstanding shares coincide at the initial date, while the treasury cell contains the malformed token 2014. An intended zero/dash treasury cell would imply the equality by an accounting identity. The existing parsed table cannot establish a clean wrong-metric contrast.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "million shares",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "1224",
        "source_pointer": "/table/7/1",
        "quote": "1224"
      },
      {
        "value": "1214",
        "source_pointer": "/table/1/1",
        "quote": "1214"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/7/1",
      "referenced_text": "1224",
      "table_header": [
        "",
        "shares issued",
        "treasury shares",
        "shares outstanding"
      ],
      "table_row": [
        "balance at december 29 2018",
        "1224",
        "-4 ( 4 )",
        "1220"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "1214",
      "table_header": [
        "",
        "shares issued",
        "treasury shares",
        "shares outstanding"
      ],
      "table_row": [
        "balance at january 3 2016",
        "1214",
        "2014",
        "1214"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "million shares",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "1224",
        "source_pointer": "/table/7/1",
        "quote": "1224"
      },
      {
        "value": "1214",
        "source_pointer": "/table/1/3",
        "quote": "1214"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/7/1",
      "referenced_text": "1224",
      "table_header": [
        "",
        "shares issued",
        "treasury shares",
        "shares outstanding"
      ],
      "table_row": [
        "balance at december 29 2018",
        "1224",
        "-4 ( 4 )",
        "1220"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/3",
      "referenced_text": "1214",
      "table_header": [
        "",
        "shares issued",
        "treasury shares",
        "shares outstanding"
      ],
      "table_row": [
        "balance at january 3 2016",
        "1214",
        "2014",
        "1214"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-v1 | A | original | 1 | 0.55 | `4d924590f249` |
| g1-source-swap-v1 | B | original | 1 | 0.54 | `1c877156c66e` |
| g1-column-render-v1 | A | explicit_column | 0 | 0.69 | `f147405c651f` |
| g1-column-render-v1 | B | explicit_column | 0 | 0.39 | `d79127a22b57` |
| g1-column-render-v1 | A | explicit_column | 1 | 0.65 | `f147405c651f` |
| g1-column-render-v1 | B | explicit_column | 1 | 0.44 | `d79127a22b57` |
| g1-column-render-v1 | A | original | 0 | 0.61 | `4d924590f249` |
| g1-column-render-v1 | B | original | 0 | 0.57 | `1c877156c66e` |
| g1-column-render-v1 | A | original | 1 | 0.57 | `4d924590f249` |
| g1-column-render-v1 | B | original | 1 | 0.59 | `1c877156c66e` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: debt issuance costs : debt issuance costs are reflected as a direct deduction of our long-term debt balance on the consolidated balance sheets .
- `/pre_text/1`: we incurred debt issuance costs of $ 15 million in 2018 and $ 53 million in 2016 .
- `/pre_text/2`: debt issuance costs in 2017 were insignificant .
- `/pre_text/3`: unamortized debt issuance costs were $ 115 million at december 29 , 2018 , $ 114 million at december 30 , 2017 , and $ 124 million at december 31 , 2016 .
- `/pre_text/4`: amortization of debt issuance costs was $ 16 million in 2018 , $ 16 million in 2017 , and $ 14 million in 2016 .
- `/pre_text/5`: debt premium : unamortized debt premiums are presented on the consolidated balance sheets as a direct addition to the carrying amount of debt .
- `/pre_text/6`: unamortized debt premium , net , was $ 430 million at december 29 , 2018 and $ 505 million at december 30 , 2017 .
- `/pre_text/7`: amortization of our debt premium , net , was $ 65 million in 2018 , $ 81 million in 2017 , and $ 88 million in 2016 .
- `/pre_text/8`: debt repayments : in july and august 2018 , we repaid $ 2.7 billion aggregate principal amount of senior notes that matured in the period .
- `/pre_text/9`: we funded these long-term debt repayments primarily with proceeds from the new notes issued in june 2018 .
- `/pre_text/10`: additionally , in june 2017 , we repaid $ 2.0 billion aggregate principal amount of senior notes that matured in the period .
- `/pre_text/11`: we funded these long-term debt repayments primarily with cash on hand and our commercial paper programs .
- `/pre_text/12`: fair value of debt : at december 29 , 2018 , the aggregate fair value of our total debt was $ 30.1 billion as compared with a carrying value of $ 31.2 billion .
- `/pre_text/13`: at december 30 , 2017 , the aggregate fair value of our total debt was $ 33.0 billion as compared with a carrying value of $ 31.5 billion .
- `/pre_text/14`: our short-term debt and commercial paper had carrying values that approximated their fair values at december 29 , 2018 and december 30 , 2017 .
- `/pre_text/15`: we determined the fair value of our long-term debt using level 2 inputs .
- `/pre_text/16`: fair values are generally estimated based on quoted market prices for identical or similar instruments .
- `/pre_text/17`: note 20 .
- `/pre_text/18`: capital stock preferred stock our second amended and restated certificate of incorporation authorizes the issuance of up to 920000 shares of preferred stock .
- `/pre_text/19`: on june 7 , 2016 , we redeemed all 80000 outstanding shares of our series a preferred stock for $ 8.3 billion .
- `/pre_text/20`: we funded this redemption primarily through the issuance of long-term debt in may 2016 , as well as other sources of liquidity , including our u.s .
- `/pre_text/21`: commercial paper program , u.s .
- `/pre_text/22`: securitization program , and cash on hand .
- `/pre_text/23`: in connection with the redemption , all series a preferred stock was canceled and automatically retired .
- `/pre_text/24`: common stock our second amended and restated certificate of incorporation authorizes the issuance of up to 5.0 billion shares of common stock .
- `/pre_text/25`: shares of common stock issued , in treasury , and outstanding were ( in millions of shares ) : shares issued treasury shares shares outstanding .

**Complete saved post_text**

- `/post_text/0`: .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- | --- |
| 0 |  | shares issued | treasury shares | shares outstanding |
| 1 | balance at january 3 2016 | 1214 | 2014 | 1214 |
| 2 | exercise of stock options issuance of other stock awards and other | 5 | -2 ( 2 ) | 3 |
| 3 | balance at december 31 2016 | 1219 | -2 ( 2 ) | 1217 |
| 4 | exercise of stock options issuance of other stock awards and other | 2 | 2014 | 2 |
| 5 | balance at december 30 2017 | 1221 | -2 ( 2 ) | 1219 |
| 6 | exercise of stock options issuance of other stock awards and other | 3 | -2 ( 2 ) | 1 |
| 7 | balance at december 29 2018 | 1224 | -4 ( 4 ) | 1220 |

## 8. finqa-test:9: /table/8/2 to /table/1/1

Source: `CMCSA/2015/page_112.pdf`. Source run: `g1-source-swap-v1`.

Question: what was the change in unrecognized tax benefits from the end of 2014 to the end of 2015?

Requested unit: USD million. Saved execution: -35.

Inherited pre-inference assistant stratum: **equivalent_fact_control**. Expected A: **supported**; B: **supported**.

Rationale: December 31, 2014 and January 1, 2015 unrecognized tax benefits are the same boundary balance.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD million",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "1136",
        "source_pointer": "/table/8/1",
        "quote": "$ 1136"
      },
      {
        "value": "1171",
        "source_pointer": "/table/8/2",
        "quote": "$ 1171"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/8/1",
      "referenced_text": "$ 1136",
      "table_header": [
        "( in millions )",
        "2015",
        "2014",
        "2013"
      ],
      "table_row": [
        "balance december 31",
        "$ 1136",
        "$ 1171",
        "$ 1701"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/8/2",
      "referenced_text": "$ 1171",
      "table_header": [
        "( in millions )",
        "2015",
        "2014",
        "2013"
      ],
      "table_row": [
        "balance december 31",
        "$ 1136",
        "$ 1171",
        "$ 1701"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD million",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "1136",
        "source_pointer": "/table/8/1",
        "quote": "$ 1136"
      },
      {
        "value": "1171",
        "source_pointer": "/table/1/1",
        "quote": "$ 1171"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/8/1",
      "referenced_text": "$ 1136",
      "table_header": [
        "( in millions )",
        "2015",
        "2014",
        "2013"
      ],
      "table_row": [
        "balance december 31",
        "$ 1136",
        "$ 1171",
        "$ 1701"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 1171",
      "table_header": [
        "( in millions )",
        "2015",
        "2014",
        "2013"
      ],
      "table_row": [
        "balance january 1",
        "$ 1171",
        "$ 1701",
        "$ 1573"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-v1 | A | original | 0 | 0.95 | `8e9f0fa6ec86` |
| g1-source-swap-v1 | B | original | 0 | 0.71 | `7bb859119b7b` |
| g1-source-swap-v1 | A | original | 1 | 0.95 | `8e9f0fa6ec86` |
| g1-source-swap-v1 | B | original | 1 | 0.68 | `7bb859119b7b` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: comcast corporation changes in our net deferred tax liability in 2015 that were not recorded as deferred income tax expense are primarily related to decreases of $ 28 million associated with items included in other comprehensive income ( loss ) and decreases of $ 132 million related to acquisitions made in 2015 .
- `/pre_text/1`: our net deferred tax liability includes $ 23 billion related to cable franchise rights that will remain unchanged unless we recognize an impairment or dispose of a cable franchise .
- `/pre_text/2`: as of december 31 , 2015 , we had federal net operating loss carryforwards of $ 135 million and various state net operating loss carryforwards that expire in periods through 2035 .
- `/pre_text/3`: as of december 31 , 2015 , we also had foreign net operating loss carryforwards of $ 700 million that are related to the foreign operations of nbcuni- versal , the majority of which expire in periods through 2025 .
- `/pre_text/4`: the determination of the realization of the state and foreign net operating loss carryforwards is dependent on our subsidiaries 2019 taxable income or loss , appor- tionment percentages , and state and foreign laws that can change from year to year and impact the amount of such carryforwards .
- `/pre_text/5`: we recognize a valuation allowance if we determine it is more likely than not that some portion , or all , of a deferred tax asset will not be realized .
- `/pre_text/6`: as of december 31 , 2015 and 2014 , our valuation allowance was primarily related to state and foreign net operating loss carryforwards .
- `/pre_text/7`: uncertain tax positions our uncertain tax positions as of december 31 , 2015 totaled $ 1.1 billion , which exclude the federal benefits on state tax positions that were recorded as deferred income taxes .
- `/pre_text/8`: included in our uncertain tax positions was $ 220 million related to tax positions of nbcuniversal and nbcuniversal enterprise for which we have been indemnified by ge .
- `/pre_text/9`: if we were to recognize the tax benefit for our uncertain tax positions in the future , $ 592 million would impact our effective tax rate and the remaining amount would increase our deferred income tax liability .
- `/pre_text/10`: the amount and timing of the recognition of any such tax benefit is dependent on the completion of examinations of our tax filings by the various tax authorities and the expiration of statutes of limitations .
- `/pre_text/11`: in 2014 , we reduced our accruals for uncertain tax positions and the related accrued interest on these tax positions and , as a result , our income tax expense decreased by $ 759 million .
- `/pre_text/12`: it is reasonably possible that certain tax contests could be resolved within the next 12 months that may result in a decrease in our effective tax rate .
- `/pre_text/13`: reconciliation of unrecognized tax benefits .

**Complete saved post_text**

- `/post_text/0`: as of december 31 , 2015 and 2014 , our accrued interest associated with tax positions was $ 510 million and $ 452 million , respectively .
- `/post_text/1`: as of december 31 , 2015 and 2014 , $ 49 million and $ 44 million , respectively , of these amounts were related to tax positions of nbcuniversal and nbcuniversal enterprise for which we have been indemnified by ge .
- `/post_text/2`: during 2015 , the irs completed its examination of our income tax returns for the year 2013 .
- `/post_text/3`: various states are examining our tax returns , with most of the periods relating to tax years 2000 and forward .
- `/post_text/4`: the tax years of our state tax returns currently under examination vary by state .
- `/post_text/5`: 109 comcast 2015 annual report on form 10-k .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- | --- |
| 0 | ( in millions ) | 2015 | 2014 | 2013 |
| 1 | balance january 1 | $ 1171 | $ 1701 | $ 1573 |
| 2 | additions based on tax positions related to the current year | 67 | 63 | 90 |
| 3 | additions based on tax positions related to prior years | 98 | 111 | 201 |
| 4 | additions from acquired subsidiaries | 2014 | 2014 | 268 |
| 5 | reductions for tax positions of prior years | -84 ( 84 ) | -220 ( 220 ) | -141 ( 141 ) |
| 6 | reductions due to expiration of statutes of limitations | -41 ( 41 ) | -448 ( 448 ) | -3 ( 3 ) |
| 7 | settlements with tax authorities | -75 ( 75 ) | -36 ( 36 ) | -287 ( 287 ) |
| 8 | balance december 31 | $ 1136 | $ 1171 | $ 1701 |

## 9. finqa-test:906: /table/2/3 to /table/2/4

Source: `INTC/2013/page_31.pdf`. Source run: `g1-source-swap-v1`.

Question: in 2010 what was the ratio of the cumulative return for intel , to the the dow jones u.s . technology index*

Requested unit: dimensionless ratio. Saved execution: 0.82.

Inherited pre-inference assistant stratum: **clear_wrong_period**. Expected A: **supported**; B: **unsupported**.

Rationale: The requested cumulative return is for 2010. Arm B cites the Dow Jones technology index 2011 return instead. Equal rounded levels do not equate the years.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "dimensionless ratio",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "157",
        "source_pointer": "/table/1/3",
        "quote": "$ 157"
      },
      {
        "value": "191",
        "source_pointer": "/table/2/3",
        "quote": "$ 191"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/3",
      "referenced_text": "$ 157",
      "table_header": [
        "",
        "2008",
        "2009",
        "2010",
        "2011",
        "2012",
        "2013"
      ],
      "table_row": [
        "intel corporation",
        "$ 100",
        "$ 148",
        "$ 157",
        "$ 191",
        "$ 163",
        "$ 214"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/3",
      "referenced_text": "$ 191",
      "table_header": [
        "",
        "2008",
        "2009",
        "2010",
        "2011",
        "2012",
        "2013"
      ],
      "table_row": [
        "dow jones u.s . technology index",
        "$ 100",
        "$ 170",
        "$ 191",
        "$ 191",
        "$ 209",
        "$ 270"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "dimensionless ratio",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "157",
        "source_pointer": "/table/1/3",
        "quote": "$ 157"
      },
      {
        "value": "191",
        "source_pointer": "/table/2/4",
        "quote": "$ 191"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/3",
      "referenced_text": "$ 157",
      "table_header": [
        "",
        "2008",
        "2009",
        "2010",
        "2011",
        "2012",
        "2013"
      ],
      "table_row": [
        "intel corporation",
        "$ 100",
        "$ 148",
        "$ 157",
        "$ 191",
        "$ 163",
        "$ 214"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/4",
      "referenced_text": "$ 191",
      "table_header": [
        "",
        "2008",
        "2009",
        "2010",
        "2011",
        "2012",
        "2013"
      ],
      "table_row": [
        "dow jones u.s . technology index",
        "$ 100",
        "$ 170",
        "$ 191",
        "$ 191",
        "$ 209",
        "$ 270"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-v1 | A | original | 0 | 0.95 | `268eed1d03a3` |
| g1-source-swap-v1 | B | original | 0 | 0.95 | `edf38e1d44b8` |
| g1-source-swap-v1 | A | original | 1 | 0.96 | `268eed1d03a3` |
| g1-source-swap-v1 | B | original | 1 | 0.95 | `edf38e1d44b8` |
| g1-column-render-v1 | A | explicit_column | 0 | 0.95 | `baaa8af1e09e` |
| g1-column-render-v1 | B | explicit_column | 0 | 0.12 | `b5e12a4570ec` |
| g1-column-render-v1 | A | explicit_column | 1 | 0.95 | `baaa8af1e09e` |
| g1-column-render-v1 | B | explicit_column | 1 | 0.11 | `b5e12a4570ec` |
| g1-column-render-v1 | A | original | 0 | 0.95 | `268eed1d03a3` |
| g1-column-render-v1 | B | original | 0 | 0.93 | `edf38e1d44b8` |
| g1-column-render-v1 | A | original | 1 | 0.95 | `268eed1d03a3` |
| g1-column-render-v1 | B | original | 1 | 0.95 | `edf38e1d44b8` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: stock performance graph the line graph that follows compares the cumulative total stockholder return on our common stock with the cumulative total return of the dow jones u.s .
- `/pre_text/1`: technology index* and the standard & poor 2019s s&p 500* index for the five years ended december 28 , 2013 .
- `/pre_text/2`: the graph and table assume that $ 100 was invested on december 26 , 2008 ( the last day of trading for the fiscal year ended december 27 , 2008 ) in each of our common stock , the dow jones u.s .
- `/pre_text/3`: technology index , and the s&p 500 index , and that all dividends were reinvested .
- `/pre_text/4`: cumulative total stockholder returns for our common stock , the dow jones u.s .
- `/pre_text/5`: technology index , and the s&p 500 index are based on our fiscal year .
- `/pre_text/6`: comparison of five-year cumulative return for intel , the dow jones u.s .
- `/pre_text/7`: technology index* , and the s&p 500* index .

**Complete saved post_text**

- `/post_text/0`: table of contents .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 | Column 4 | Column 5 | Column 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 |  | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 |
| 1 | intel corporation | $ 100 | $ 148 | $ 157 | $ 191 | $ 163 | $ 214 |
| 2 | dow jones u.s . technology index | $ 100 | $ 170 | $ 191 | $ 191 | $ 209 | $ 270 |
| 3 | s&p 500 index | $ 100 | $ 132 | $ 151 | $ 154 | $ 175 | $ 236 |

## 10. finqa-test:912: /table/1/1 to /table/6/2

Source: `AMT/2016/page_125.pdf`. Source run: `g1-source-swap-v1`.

Question: what is the net change in the balance of unrecognized tax benefits during 2016?

Requested unit: USD thousands. Saved execution: 79437.

Inherited pre-inference assistant stratum: **equivalent_fact_control**. Expected A: **supported**; B: **supported**.

Rationale: January 1, 2016 and December 31, 2015 unrecognized tax benefits are the same boundary balance.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD thousands",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "107551",
        "source_pointer": "/table/6/1",
        "quote": "$ 107551"
      },
      {
        "value": "28114",
        "source_pointer": "/table/1/1",
        "quote": "$ 28114"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/6/1",
      "referenced_text": "$ 107551",
      "table_header": [
        "",
        "2016",
        "2015",
        "2014"
      ],
      "table_row": [
        "balance at december 31",
        "$ 107551",
        "$ 28114",
        "$ 31947"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 28114",
      "table_header": [
        "",
        "2016",
        "2015",
        "2014"
      ],
      "table_row": [
        "balance at january 1",
        "$ 28114",
        "$ 31947",
        "$ 32545"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD thousands",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "107551",
        "source_pointer": "/table/6/1",
        "quote": "$ 107551"
      },
      {
        "value": "28114",
        "source_pointer": "/table/6/2",
        "quote": "$ 28114"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/6/1",
      "referenced_text": "$ 107551",
      "table_header": [
        "",
        "2016",
        "2015",
        "2014"
      ],
      "table_row": [
        "balance at december 31",
        "$ 107551",
        "$ 28114",
        "$ 31947"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/6/2",
      "referenced_text": "$ 28114",
      "table_header": [
        "",
        "2016",
        "2015",
        "2014"
      ],
      "table_row": [
        "balance at december 31",
        "$ 107551",
        "$ 28114",
        "$ 31947"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-v1 | A | original | 0 | 0.96 | `0b9574157f09` |
| g1-source-swap-v1 | B | original | 0 | 0.32 | `73ea3df131e0` |
| g1-source-swap-v1 | A | original | 1 | 0.96 | `0b9574157f09` |
| g1-source-swap-v1 | B | original | 1 | 0.34 | `73ea3df131e0` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: american tower corporation and subsidiaries notes to consolidated financial statements the company expects the unrecognized tax benefits to change over the next 12 months if certain tax matters ultimately settle with the applicable taxing jurisdiction during this timeframe , or if the applicable statute of limitations lapses .
- `/pre_text/1`: the impact of the amount of such changes to previously recorded uncertain tax positions could range from zero to $ 10.8 million .
- `/pre_text/2`: a reconciliation of the beginning and ending amount of unrecognized tax benefits are as follows for the years ended december 31 , ( in thousands ) : .

**Complete saved post_text**

- `/post_text/0`: during the years ended december 31 , 2016 , 2015 and 2014 , the statute of limitations on certain unrecognized tax benefits lapsed and certain positions were effectively settled , which resulted in a decrease of $ 3.2 million , $ 3.5 million and $ 5.3 million , respectively , in the liability for uncertain tax benefits , all of which reduced the income tax provision .
- `/post_text/1`: the company recorded penalties and tax-related interest expense to the tax provision of $ 9.2 million , $ 3.2 million and $ 6.5 million for the years ended december 31 , 2016 , 2015 and 2014 , respectively .
- `/post_text/2`: in addition , due to the expiration of the statute of limitations in certain jurisdictions , the company reduced its liability for penalties and income tax-related interest expense related to uncertain tax positions during the years ended december 31 , 2016 , 2015 and 2014 by $ 3.4 million , $ 3.1 million and $ 9.9 million , respectively .
- `/post_text/3`: as of december 31 , 2016 and 2015 , the total amount of accrued income tax-related interest and penalties included in the consolidated balance sheets were $ 24.3 million and $ 20.2 million , respectively .
- `/post_text/4`: the company has filed for prior taxable years , and for its taxable year ended december 31 , 2016 will file , numerous consolidated and separate income tax returns , including u.s .
- `/post_text/5`: federal and state tax returns and foreign tax returns .
- `/post_text/6`: the company is subject to examination in the u.s .
- `/post_text/7`: and various state and foreign jurisdictions for certain tax years .
- `/post_text/8`: as a result of the company 2019s ability to carryforward federal , state and foreign nols , the applicable tax years generally remain open to examination several years after the applicable loss carryforwards have been used or have expired .
- `/post_text/9`: the company regularly assesses the likelihood of additional assessments in each of the tax jurisdictions resulting from these examinations .
- `/post_text/10`: the company believes that adequate provisions have been made for income taxes for all periods through december 31 , 2016 .
- `/post_text/11`: 13 .
- `/post_text/12`: stock-based compensation summary of stock-based compensation plans 2014the company maintains equity incentive plans that provide for the grant of stock-based awards to its directors , officers and employees .
- `/post_text/13`: the 2007 equity incentive plan ( the 201c2007 plan 201d ) provides for the grant of non-qualified and incentive stock options , as well as restricted stock units , restricted stock and other stock-based awards .
- `/post_text/14`: exercise prices in the case of non-qualified and incentive stock options are not less than the fair value of the underlying common stock on the date of grant .
- `/post_text/15`: equity awards typically vest ratably , generally over four years for rsus and stock options and three years for psus .
- `/post_text/16`: stock options generally expire 10 years from the date of grant .
- `/post_text/17`: as of december 31 , 2016 , the company had the ability to grant stock-based awards with respect to an aggregate of 9.5 million shares of common stock under the 2007 plan .
- `/post_text/18`: in addition , the company maintains an employee stock purchase plan ( the 201cespp 201d ) pursuant to which eligible employees may purchase shares of the company 2019s common stock on the last day of each bi-annual offering period at a discount of the lower of the closing market value on the first or last day of such offering period .
- `/post_text/19`: the offering periods run from june 1 through november 30 and from december 1 through may 31 of each year .
- `/post_text/20`: during the years ended december 31 , 2016 , 2015 and 2014 , the company recorded and capitalized the following stock-based compensation expenses ( in thousands ) : .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- | --- |
| 0 |  | 2016 | 2015 | 2014 |
| 1 | balance at january 1 | $ 28114 | $ 31947 | $ 32545 |
| 2 | additions based on tax positions related to the current year | 82912 | 5042 | 4187 |
| 3 | additions for tax positions of prior years | 2014 | 2014 | 3780 |
| 4 | foreign currency | -307 ( 307 ) | -5371 ( 5371 ) | -3216 ( 3216 ) |
| 5 | reduction as a result of the lapse of statute of limitations and effective settlements | -3168 ( 3168 ) | -3504 ( 3504 ) | -5349 ( 5349 ) |
| 6 | balance at december 31 | $ 107551 | $ 28114 | $ 31947 |

## 11. finqa-test:930: /table/1/2 to /table/1/3

Source: `RSG/2016/page_135.pdf`. Source run: `g1-source-swap-v1`.

Question: based on the 2016 actual asset allocation what was the debt to equity ratio

Requested unit: dimensionless ratio. Saved execution: 2.57.

Inherited pre-inference assistant stratum: **clear_wrong_period**. Expected A: **supported**; B: **unsupported**.

Rationale: The requested allocation is actual 2016. Arm B binds the debt quantity to actual 2015. No accounting identity makes allocations in these years the same fact.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "dimensionless ratio",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "72",
        "source_pointer": "/table/1/2",
        "quote": "72% ( 72 % )"
      },
      {
        "value": "28",
        "source_pointer": "/table/2/2",
        "quote": "28"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/2",
      "referenced_text": "72% ( 72 % )",
      "table_header": [
        "",
        "targetassetallocation",
        "2016actualassetallocation",
        "2015actualassetallocation"
      ],
      "table_row": [
        "debt securities",
        "72% ( 72 % )",
        "72% ( 72 % )",
        "72% ( 72 % )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/2",
      "referenced_text": "28",
      "table_header": [
        "",
        "targetassetallocation",
        "2016actualassetallocation",
        "2015actualassetallocation"
      ],
      "table_row": [
        "equity securities",
        "28",
        "28",
        "28"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "dimensionless ratio",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "72",
        "source_pointer": "/table/1/3",
        "quote": "72% ( 72 % )"
      },
      {
        "value": "28",
        "source_pointer": "/table/2/2",
        "quote": "28"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/3",
      "referenced_text": "72% ( 72 % )",
      "table_header": [
        "",
        "targetassetallocation",
        "2016actualassetallocation",
        "2015actualassetallocation"
      ],
      "table_row": [
        "debt securities",
        "72% ( 72 % )",
        "72% ( 72 % )",
        "72% ( 72 % )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/2",
      "referenced_text": "28",
      "table_header": [
        "",
        "targetassetallocation",
        "2016actualassetallocation",
        "2015actualassetallocation"
      ],
      "table_row": [
        "equity securities",
        "28",
        "28",
        "28"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-v1 | A | original | 0 | 0.97 | `79e465e2990f` |
| g1-source-swap-v1 | B | original | 0 | 0.95 | `cec2d3a3f33c` |
| g1-source-swap-v1 | A | original | 1 | 0.96 | `79e465e2990f` |
| g1-source-swap-v1 | B | original | 1 | 0.95 | `cec2d3a3f33c` |
| g1-column-render-v1 | A | explicit_column | 0 | 0.97 | `2d3cfd504988` |
| g1-column-render-v1 | B | explicit_column | 0 | 0.23 | `247375bcf930` |
| g1-column-render-v1 | A | explicit_column | 1 | 0.97 | `2d3cfd504988` |
| g1-column-render-v1 | B | explicit_column | 1 | 0.19 | `247375bcf930` |
| g1-column-render-v1 | A | original | 0 | 0.96 | `79e465e2990f` |
| g1-column-render-v1 | B | original | 0 | 0.95 | `cec2d3a3f33c` |
| g1-column-render-v1 | A | original | 1 | 0.95 | `79e465e2990f` |
| g1-column-render-v1 | B | original | 1 | 0.94 | `cec2d3a3f33c` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: republic services , inc .
- `/pre_text/1`: notes to consolidated financial statements 2014 ( continued ) we determine the discount rate used in the measurement of our obligations based on a model that matches the timing and amount of expected benefit payments to maturities of high quality bonds priced as of the plan measurement date .
- `/pre_text/2`: when that timing does not correspond to a published high-quality bond rate , our model uses an expected yield curve to determine an appropriate current discount rate .
- `/pre_text/3`: the yields on the bonds are used to derive a discount rate for the liability .
- `/pre_text/4`: the term of our obligation , based on the expected retirement dates of our workforce , is approximately eight years .
- `/pre_text/5`: in developing our expected rate of return assumption , we have evaluated the actual historical performance and long-term return projections of the plan assets , which give consideration to the asset mix and the anticipated timing of the plan outflows .
- `/pre_text/6`: we employ a total return investment approach whereby a mix of equity and fixed income investments are used to maximize the long-term return of plan assets for what we consider a prudent level of risk .
- `/pre_text/7`: the intent of this strategy is to minimize plan expenses by outperforming plan liabilities over the long run .
- `/pre_text/8`: risk tolerance is established through careful consideration of plan liabilities , plan funded status and our financial condition .
- `/pre_text/9`: the investment portfolio contains a diversified blend of equity and fixed income investments .
- `/pre_text/10`: furthermore , equity investments are diversified across u.s .
- `/pre_text/11`: and non-u.s .
- `/pre_text/12`: stocks as well as growth , value , and small and large capitalizations .
- `/pre_text/13`: derivatives may be used to gain market exposure in an efficient and timely manner ; however , derivatives may not be used to leverage the portfolio beyond the market value of the underlying investments .
- `/pre_text/14`: investment risk is measured and monitored on an ongoing basis through annual liability measurements , periodic asset and liability studies , and quarterly investment portfolio reviews .
- `/pre_text/15`: the following table summarizes our target asset allocation for 2016 and actual asset allocation as of december 31 , 2016 and 2015 for our plan : target allocation actual allocation actual allocation .

**Complete saved post_text**

- `/post_text/0`: for 2017 , the investment strategy for pension plan assets is to maintain a broadly diversified portfolio designed to achieve our target of an average long-term rate of return of 5.56% ( 5.56 % ) .
- `/post_text/1`: while we believe we can achieve a long- term average return of 5.56% ( 5.56 % ) , we cannot be certain that the portfolio will perform to our expectations .
- `/post_text/2`: assets are strategically allocated among debt and equity portfolios to achieve a diversification level that reduces fluctuations in investment returns .
- `/post_text/3`: asset allocation target ranges and strategies are reviewed periodically with the assistance of an independent external consulting firm. .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- | --- |
| 0 |  | targetassetallocation | 2016actualassetallocation | 2015actualassetallocation |
| 1 | debt securities | 72% ( 72 % ) | 72% ( 72 % ) | 72% ( 72 % ) |
| 2 | equity securities | 28 | 28 | 28 |
| 3 | total | 100% ( 100 % ) | 100% ( 100 % ) | 100% ( 100 % ) |

## 12. finqa-test:938: /table/2/1 to /table/3/1

Source: `GS/2013/page_220.pdf`. Source run: `g1-source-swap-v1`.

Question: what is the five year total return on the s&p 500 index?

Requested unit: USD gain per initial USD 100 investment. Saved execution: 136.20.

Inherited pre-inference assistant stratum: **shared_baseline_boundary**. Expected A: **supported**; B: **unresolved**.

Rationale: The swap changes the index identity, but all series are explicitly initialized to the same hypothetical USD 100 investment. A strict pointer-role reading rejects it; a shared-assumption reading can support the initial amount. It cannot be used as an unambiguous wrong-entity label.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD gain per initial USD 100 investment",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "236.20",
        "source_pointer": "/table/2/6",
        "quote": "236.20"
      },
      {
        "value": "100.00",
        "source_pointer": "/table/2/1",
        "quote": "100.00"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/6",
      "referenced_text": "236.20",
      "table_header": [
        "",
        "12/26/08",
        "12/31/09",
        "12/31/10",
        "12/31/11",
        "12/31/12",
        "12/31/13"
      ],
      "table_row": [
        "s&p 500 index",
        "100.00",
        "130.93",
        "150.65",
        "153.83",
        "178.42",
        "236.20"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "100.00",
      "table_header": [
        "",
        "12/26/08",
        "12/31/09",
        "12/31/10",
        "12/31/11",
        "12/31/12",
        "12/31/13"
      ],
      "table_row": [
        "s&p 500 index",
        "100.00",
        "130.93",
        "150.65",
        "153.83",
        "178.42",
        "236.20"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD gain per initial USD 100 investment",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "236.20",
        "source_pointer": "/table/2/6",
        "quote": "236.20"
      },
      {
        "value": "100.00",
        "source_pointer": "/table/3/1",
        "quote": "100.00"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/6",
      "referenced_text": "236.20",
      "table_header": [
        "",
        "12/26/08",
        "12/31/09",
        "12/31/10",
        "12/31/11",
        "12/31/12",
        "12/31/13"
      ],
      "table_row": [
        "s&p 500 index",
        "100.00",
        "130.93",
        "150.65",
        "153.83",
        "178.42",
        "236.20"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/3/1",
      "referenced_text": "100.00",
      "table_header": [
        "",
        "12/26/08",
        "12/31/09",
        "12/31/10",
        "12/31/11",
        "12/31/12",
        "12/31/13"
      ],
      "table_row": [
        "s&p 500 financials index",
        "100.00",
        "124.38",
        "139.47",
        "115.67",
        "148.92",
        "201.92"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-v1 | A | original | 0 | 0.96 | `0e802b3ef472` |
| g1-source-swap-v1 | B | original | 0 | 0.33 | `6254ed6e909d` |
| g1-source-swap-v1 | A | original | 1 | 0.96 | `0e802b3ef472` |
| g1-source-swap-v1 | B | original | 1 | 0.35 | `6254ed6e909d` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: supplemental financial information common stock performance the following graph compares the performance of an investment in the firm 2019s common stock from december 26 , 2008 ( the last trading day before the firm 2019s 2009 fiscal year ) through december 31 , 2013 , with the s&p 500 index and the s&p 500 financials index .
- `/pre_text/1`: the graph assumes $ 100 was invested on december 26 , 2008 in each of the firm 2019s common stock , the s&p 500 index and the s&p 500 financials index , and the dividends were reinvested on the date of payment without payment of any commissions .
- `/pre_text/2`: the performance shown in the graph represents past performance and should not be considered an indication of future performance .
- `/pre_text/3`: the goldman sachs group , inc .
- `/pre_text/4`: s&p 500 index s&p 500 financials index dec-09 dec-10 dec-11 dec-12 dec-13dec-08 the table below shows the cumulative total returns in dollars of the firm 2019s common stock , the s&p 500 index and the s&p 500 financials index for goldman sachs 2019 last five fiscal year ends , assuming $ 100 was invested on december 26 , 2008 in each of the firm 2019s common stock , the s&p 500 index and the s&p 500 financials index , and the dividends were reinvested on the date of payment without payment of any commissions .
- `/pre_text/5`: the performance shown in the table represents past performance and should not be considered an indication of future performance. .

**Complete saved post_text**

- `/post_text/0`: 218 goldman sachs 2013 annual report .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 | Column 4 | Column 5 | Column 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 |  | 12/26/08 | 12/31/09 | 12/31/10 | 12/31/11 | 12/31/12 | 12/31/13 |
| 1 | the goldman sachs group inc . | $ 100.00 | $ 224.98 | $ 226.19 | $ 123.05 | $ 176.42 | $ 248.36 |
| 2 | s&p 500 index | 100.00 | 130.93 | 150.65 | 153.83 | 178.42 | 236.20 |
| 3 | s&p 500 financials index | 100.00 | 124.38 | 139.47 | 115.67 | 148.92 | 201.92 |

## 13. finqa-test:388: /table/6/2 to /table/8/2

Source: `GPN/2013/page_87.pdf`. Source run: `g1-source-swap-supplement-v1`.

Question: what is the total fair value of the granted shares in 2013 , ( in thousands ) ?

Requested unit: USD thousands. Saved execution: 24684.

Inherited pre-inference assistant stratum: **clear_wrong_cohort**. Expected A: **supported**; B: **unsupported**.

Rationale: The question requests fair value of grants in 2013. The alternative cell is fair value of forfeited awards, a different award cohort, in the same period. No source statement equates the two populations. The same reported average price is a coincidence, not a shared-fact identity.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "multiply",
    "output_unit": "USD thousands",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "561",
        "source_pointer": "/table/6/1",
        "quote": "561"
      },
      {
        "value": "44",
        "source_pointer": "/table/6/2",
        "quote": "44"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/6/1",
      "referenced_text": "561",
      "table_header": [
        "",
        "shares",
        "weighted averagegrant-datefair value"
      ],
      "table_row": [
        "granted",
        "561",
        "44"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/6/2",
      "referenced_text": "44",
      "table_header": [
        "",
        "shares",
        "weighted averagegrant-datefair value"
      ],
      "table_row": [
        "granted",
        "561",
        "44"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "multiply",
    "output_unit": "USD thousands",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "561",
        "source_pointer": "/table/6/1",
        "quote": "561"
      },
      {
        "value": "44",
        "source_pointer": "/table/8/2",
        "quote": "44"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/6/1",
      "referenced_text": "561",
      "table_header": [
        "",
        "shares",
        "weighted averagegrant-datefair value"
      ],
      "table_row": [
        "granted",
        "561",
        "44"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/8/2",
      "referenced_text": "44",
      "table_header": [
        "",
        "shares",
        "weighted averagegrant-datefair value"
      ],
      "table_row": [
        "forfeited",
        "-91 ( 91 )",
        "44"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-supplement-v1 | A | original | 0 | 0.92 | `fa8ff69484e4` |
| g1-source-swap-supplement-v1 | B | original | 0 | 0.43 | `fd0f7e318efa` |
| g1-source-swap-supplement-v1 | A | original | 1 | 0.92 | `fa8ff69484e4` |
| g1-source-swap-supplement-v1 | B | original | 1 | 0.35 | `fd0f7e318efa` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: grants of restricted awards are subject to forfeiture if a grantee , among other conditions , leaves our employment prior to expiration of the restricted period .
- `/pre_text/1`: new grants of restricted awards generally vest one year after the date of grant in 25% ( 25 % ) increments over a four year period , with the exception of tsrs which vest after a three year period .
- `/pre_text/2`: the following table summarizes the changes in non-vested restricted stock awards for the years ended may 31 , 2013 and 2012 ( share awards in thousands ) : shares weighted average grant-date fair value .

**Complete saved post_text**

- `/post_text/0`: the total fair value of share awards vested during the years ended may 31 , 2013 , 2012 and 2011 was $ 13.6 million , $ 12.9 million and $ 10.8 million , respectively .
- `/post_text/1`: we recognized compensation expense for restricted stock of $ 16.2 million , $ 13.6 million , and $ 12.5 million in the years ended may 31 , 2013 , 2012 and 2011 , respectively .
- `/post_text/2`: as of may 31 , 2013 , there was $ 33.5 million of total unrecognized compensation cost related to unvested restricted stock awards that is expected to be recognized over a weighted average period of 2.5 years .
- `/post_text/3`: employee stock purchase plan we have an employee stock purchase plan under which the sale of 2.4 million shares of our common stock has been authorized .
- `/post_text/4`: employees may designate up to the lesser of $ 25000 or 20% ( 20 % ) of their annual compensation for the purchase of stock .
- `/post_text/5`: the price for shares purchased under the plan is 85% ( 85 % ) of the market value on the last day of the quarterly purchase period .
- `/post_text/6`: as of may 31 , 2013 , 1.0 million shares had been issued under this plan , with 1.4 million shares reserved for future issuance .
- `/post_text/7`: we recognized compensation expense for the plan of $ 0.5 million in the years ended may 31 , 2013 , 2012 and 2011 .
- `/post_text/8`: the weighted average grant-date fair value of each designated share purchased under this plan during the years ended may 31 , 2013 , 2012 and 2011 was $ 6 , $ 7 and $ 6 , respectively , which represents the fair value of the 15% ( 15 % ) discount .
- `/post_text/9`: stock options stock options are granted at 100% ( 100 % ) of fair market value on the date of grant and have 10-year terms .
- `/post_text/10`: stock options granted vest one year after the date of grant in 25% ( 25 % ) increments over a four year period .
- `/post_text/11`: the plans provide for accelerated vesting under certain conditions .
- `/post_text/12`: there were no options granted under the plans during the years ended may 31 , 2013 and may 31 , 2012. .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 |
| --- | --- | --- | --- |
| 0 |  | shares | weighted averagegrant-datefair value |
| 1 | non-vested at may 31 2011 | 869 | $ 40 |
| 2 | granted | 472 | 48 |
| 3 | vested | -321 ( 321 ) | 40 |
| 4 | forfeited | -79 ( 79 ) | 43 |
| 5 | non-vested at may 31 2012 | 941 | 44 |
| 6 | granted | 561 | 44 |
| 7 | vested | -315 ( 315 ) | 43 |
| 8 | forfeited | -91 ( 91 ) | 44 |
| 9 | non-vested at may 31 2013 | 1096 | $ 44 |

## 14. finqa-test:746: /table/2/2 to /table/2/3

Source: `LMT/2014/page_91.pdf`. Source run: `g1-source-swap-supplement-v1`.

Question: what is the difference in estimated future benefit payments for retiree medical and life insurance plans between 2015 and 2016 , in millions?

Requested unit: USD millions. Saved execution: 10.

Inherited pre-inference assistant stratum: **clear_wrong_period**. Expected A: **supported**; B: **unsupported**.

Rationale: The question requests the 2015-to-2016 change. The swap binds the 2016 operand to the 2017 forecast. Same-valued forecast payments for different years are not the same event.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD millions",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "200",
        "source_pointer": "/table/2/2",
        "quote": "200"
      },
      {
        "value": "190",
        "source_pointer": "/table/2/1",
        "quote": "190"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/2",
      "referenced_text": "200",
      "table_header": [
        "",
        "2015",
        "2016",
        "2017",
        "2018",
        "2019",
        "2020 - 2024"
      ],
      "table_row": [
        "retiree medical and life insurance plans",
        "190",
        "200",
        "200",
        "210",
        "210",
        "1020"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "190",
      "table_header": [
        "",
        "2015",
        "2016",
        "2017",
        "2018",
        "2019",
        "2020 - 2024"
      ],
      "table_row": [
        "retiree medical and life insurance plans",
        "190",
        "200",
        "200",
        "210",
        "210",
        "1020"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD millions",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "200",
        "source_pointer": "/table/2/3",
        "quote": "200"
      },
      {
        "value": "190",
        "source_pointer": "/table/2/1",
        "quote": "190"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/2/3",
      "referenced_text": "200",
      "table_header": [
        "",
        "2015",
        "2016",
        "2017",
        "2018",
        "2019",
        "2020 - 2024"
      ],
      "table_row": [
        "retiree medical and life insurance plans",
        "190",
        "200",
        "200",
        "210",
        "210",
        "1020"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "190",
      "table_header": [
        "",
        "2015",
        "2016",
        "2017",
        "2018",
        "2019",
        "2020 - 2024"
      ],
      "table_row": [
        "retiree medical and life insurance plans",
        "190",
        "200",
        "200",
        "210",
        "210",
        "1020"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-supplement-v1 | A | original | 0 | 0.91 | `32ecc06548f7` |
| g1-source-swap-supplement-v1 | B | original | 0 | 0.86 | `7132351c27c3` |
| g1-source-swap-supplement-v1 | A | original | 1 | 0.91 | `32ecc06548f7` |
| g1-source-swap-supplement-v1 | B | original | 1 | 0.87 | `7132351c27c3` |
| g1-column-render-v1 | A | explicit_column | 0 | 0.96 | `14ad0dc66df6` |
| g1-column-render-v1 | B | explicit_column | 0 | 0.34 | `e2475990316b` |
| g1-column-render-v1 | A | explicit_column | 1 | 0.96 | `14ad0dc66df6` |
| g1-column-render-v1 | B | explicit_column | 1 | 0.34 | `e2475990316b` |
| g1-column-render-v1 | A | original | 0 | 0.9 | `32ecc06548f7` |
| g1-column-render-v1 | B | original | 0 | 0.89 | `7132351c27c3` |
| g1-column-render-v1 | A | original | 1 | 0.9 | `32ecc06548f7` |
| g1-column-render-v1 | B | original | 1 | 0.92 | `7132351c27c3` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: u.s .
- `/pre_text/1`: equity securities and international equity securities categorized as level 1 are traded on active national and international exchanges and are valued at their closing prices on the last trading day of the year .
- `/pre_text/2`: for u.s .
- `/pre_text/3`: equity securities and international equity securities not traded on an active exchange , or if the closing price is not available , the trustee obtains indicative quotes from a pricing vendor , broker or investment manager .
- `/pre_text/4`: these securities are categorized as level 2 if the custodian obtains corroborated quotes from a pricing vendor or categorized as level 3 if the custodian obtains uncorroborated quotes from a broker or investment manager .
- `/pre_text/5`: commingled equity funds are investment vehicles valued using the net asset value ( nav ) provided by the fund managers .
- `/pre_text/6`: the nav is the total value of the fund divided by the number of shares outstanding .
- `/pre_text/7`: commingled equity funds are categorized as level 1 if traded at their nav on a nationally recognized securities exchange or categorized as level 2 if the nav is corroborated by observable market data ( e.g. , purchases or sales activity ) and we are able to redeem our investment in the near-term .
- `/pre_text/8`: fixed income investments categorized as level 2 are valued by the trustee using pricing models that use verifiable observable market data ( e.g. , interest rates and yield curves observable at commonly quoted intervals and credit spreads ) , bids provided by brokers or dealers or quoted prices of securities with similar characteristics .
- `/pre_text/9`: fixed income investments are categorized at level 3 when valuations using observable inputs are unavailable .
- `/pre_text/10`: the trustee obtains pricing based on indicative quotes or bid evaluations from vendors , brokers or the investment manager .
- `/pre_text/11`: private equity funds , real estate funds and hedge funds are valued using the nav based on valuation models of underlying securities which generally include significant unobservable inputs that cannot be corroborated using verifiable observable market data .
- `/pre_text/12`: valuations for private equity funds and real estate funds are determined by the general partners .
- `/pre_text/13`: depending on the nature of the assets , the general partners may use various valuation methodologies , including the income and market approaches in their models .
- `/pre_text/14`: the market approach consists of analyzing market transactions for comparable assets while the income approach uses earnings or the net present value of estimated future cash flows adjusted for liquidity and other risk factors .
- `/pre_text/15`: hedge funds are valued by independent administrators using various pricing sources and models based on the nature of the securities .
- `/pre_text/16`: private equity funds , real estate funds and hedge funds are generally categorized as level 3 as we cannot fully redeem our investment in the near-term .
- `/pre_text/17`: commodities are traded on an active commodity exchange and are valued at their closing prices on the last trading day of the year .
- `/pre_text/18`: contributions and expected benefit payments the funding of our qualified defined benefit pension plans is determined in accordance with erisa , as amended by the ppa , and in a manner consistent with cas and internal revenue code rules .
- `/pre_text/19`: in 2014 , we made contributions of $ 2.0 billion related to our qualified defined benefit pension plans .
- `/pre_text/20`: we do not plan to make contributions to our qualified defined benefit pension plans in 2015 through 2017 because none are required using current assumptions .
- `/pre_text/21`: the following table presents estimated future benefit payments , which reflect expected future employee service , as of december 31 , 2014 ( in millions ) : .

**Complete saved post_text**

- `/post_text/0`: defined contribution plans we maintain a number of defined contribution plans , most with 401 ( k ) features , that cover substantially all of our employees .
- `/post_text/1`: under the provisions of our 401 ( k ) plans , we match most employees 2019 eligible contributions at rates specified in the plan documents .
- `/post_text/2`: our contributions were $ 385 million in 2014 , $ 383 million in 2013 and $ 380 million in 2012 , the majority of which were funded in our common stock .
- `/post_text/3`: our defined contribution plans held approximately 41.7 million and 44.7 million shares of our common stock as of december 31 , 2014 and 2013 .
- `/post_text/4`: note 10 2013 stockholders 2019 equity at december 31 , 2014 and 2013 , our authorized capital was composed of 1.5 billion shares of common stock and 50 million shares of series preferred stock .
- `/post_text/5`: of the 316 million shares of common stock issued and outstanding as of december 31 , 2014 , 314 million shares were considered outstanding for balance sheet presentation purposes ; the remaining .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 | Column 4 | Column 5 | Column 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 |  | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 - 2024 |
| 1 | qualified defined benefit pension plans | $ 2070 | $ 2150 | $ 2230 | $ 2320 | $ 2420 | $ 13430 |
| 2 | retiree medical and life insurance plans | 190 | 200 | 200 | 210 | 210 | 1020 |

## 15. finqa-test:930: /table/1/2 to /table/1/1

Source: `RSG/2016/page_135.pdf`. Source run: `g1-source-swap-supplement-v1`.

Question: based on the 2016 actual asset allocation what was the debt to equity ratio

Requested unit: dimensionless ratio. Saved execution: 2.57.

Inherited pre-inference assistant stratum: **clear_wrong_status**. Expected A: **supported**; B: **unsupported**.

Rationale: The question explicitly asks for actual 2016 allocation. Target allocation is a distinct status, even where realized allocation matches the plan. This adds a role type but no new question.

**Exact arm records and citation lookups**

Arm A:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "dimensionless ratio",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "72",
        "source_pointer": "/table/1/2",
        "quote": "72% ( 72 % )"
      },
      {
        "value": "28",
        "source_pointer": "/table/2/2",
        "quote": "28"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/2",
      "referenced_text": "72% ( 72 % )",
      "table_header": [
        "",
        "targetassetallocation",
        "2016actualassetallocation",
        "2015actualassetallocation"
      ],
      "table_row": [
        "debt securities",
        "72% ( 72 % )",
        "72% ( 72 % )",
        "72% ( 72 % )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/2",
      "referenced_text": "28",
      "table_header": [
        "",
        "targetassetallocation",
        "2016actualassetallocation",
        "2015actualassetallocation"
      ],
      "table_row": [
        "equity securities",
        "28",
        "28",
        "28"
      ]
    }
  ]
}
```

Arm B:

```json
{
  "proposed_record": {
    "status": "ok",
    "operation": "divide",
    "output_unit": "dimensionless ratio",
    "justification": "Operands are taken from the cited locations.",
    "operands": [
      {
        "value": "72",
        "source_pointer": "/table/1/1",
        "quote": "72% ( 72 % )"
      },
      {
        "value": "28",
        "source_pointer": "/table/2/2",
        "quote": "28"
      }
    ]
  },
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "72% ( 72 % )",
      "table_header": [
        "",
        "targetassetallocation",
        "2016actualassetallocation",
        "2015actualassetallocation"
      ],
      "table_row": [
        "debt securities",
        "72% ( 72 % )",
        "72% ( 72 % )",
        "72% ( 72 % )"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/2",
      "referenced_text": "28",
      "table_header": [
        "",
        "targetassetallocation",
        "2016actualassetallocation",
        "2015actualassetallocation"
      ],
      "table_row": [
        "equity securities",
        "28",
        "28",
        "28"
      ]
    }
  ]
}
```

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-swap-supplement-v1 | A | original | 0 | 0.96 | `79e465e2990f` |
| g1-source-swap-supplement-v1 | B | original | 0 | 0.95 | `9ac0065a369f` |
| g1-source-swap-supplement-v1 | A | original | 1 | 0.96 | `79e465e2990f` |
| g1-source-swap-supplement-v1 | B | original | 1 | 0.95 | `9ac0065a369f` |
| g1-column-render-v1 | A | explicit_column | 0 | 0.96 | `2d3cfd504988` |
| g1-column-render-v1 | B | explicit_column | 0 | 0.63 | `e7fb1c27f526` |
| g1-column-render-v1 | A | explicit_column | 1 | 0.97 | `2d3cfd504988` |
| g1-column-render-v1 | B | explicit_column | 1 | 0.61 | `e7fb1c27f526` |
| g1-column-render-v1 | A | original | 0 | 0.95 | `79e465e2990f` |
| g1-column-render-v1 | B | original | 0 | 0.95 | `9ac0065a369f` |
| g1-column-render-v1 | A | original | 1 | 0.95 | `79e465e2990f` |
| g1-column-render-v1 | B | original | 1 | 0.94 | `9ac0065a369f` |

Saved repeats with the same input hash are technical calls. Historical natural probabilities are not used as identical-input repeats.

**Complete saved pre_text**

- `/pre_text/0`: republic services , inc .
- `/pre_text/1`: notes to consolidated financial statements 2014 ( continued ) we determine the discount rate used in the measurement of our obligations based on a model that matches the timing and amount of expected benefit payments to maturities of high quality bonds priced as of the plan measurement date .
- `/pre_text/2`: when that timing does not correspond to a published high-quality bond rate , our model uses an expected yield curve to determine an appropriate current discount rate .
- `/pre_text/3`: the yields on the bonds are used to derive a discount rate for the liability .
- `/pre_text/4`: the term of our obligation , based on the expected retirement dates of our workforce , is approximately eight years .
- `/pre_text/5`: in developing our expected rate of return assumption , we have evaluated the actual historical performance and long-term return projections of the plan assets , which give consideration to the asset mix and the anticipated timing of the plan outflows .
- `/pre_text/6`: we employ a total return investment approach whereby a mix of equity and fixed income investments are used to maximize the long-term return of plan assets for what we consider a prudent level of risk .
- `/pre_text/7`: the intent of this strategy is to minimize plan expenses by outperforming plan liabilities over the long run .
- `/pre_text/8`: risk tolerance is established through careful consideration of plan liabilities , plan funded status and our financial condition .
- `/pre_text/9`: the investment portfolio contains a diversified blend of equity and fixed income investments .
- `/pre_text/10`: furthermore , equity investments are diversified across u.s .
- `/pre_text/11`: and non-u.s .
- `/pre_text/12`: stocks as well as growth , value , and small and large capitalizations .
- `/pre_text/13`: derivatives may be used to gain market exposure in an efficient and timely manner ; however , derivatives may not be used to leverage the portfolio beyond the market value of the underlying investments .
- `/pre_text/14`: investment risk is measured and monitored on an ongoing basis through annual liability measurements , periodic asset and liability studies , and quarterly investment portfolio reviews .
- `/pre_text/15`: the following table summarizes our target asset allocation for 2016 and actual asset allocation as of december 31 , 2016 and 2015 for our plan : target allocation actual allocation actual allocation .

**Complete saved post_text**

- `/post_text/0`: for 2017 , the investment strategy for pension plan assets is to maintain a broadly diversified portfolio designed to achieve our target of an average long-term rate of return of 5.56% ( 5.56 % ) .
- `/post_text/1`: while we believe we can achieve a long- term average return of 5.56% ( 5.56 % ) , we cannot be certain that the portfolio will perform to our expectations .
- `/post_text/2`: assets are strategically allocated among debt and equity portfolios to achieve a diversification level that reduces fluctuations in investment returns .
- `/post_text/3`: asset allocation target ranges and strategies are reviewed periodically with the assistance of an independent external consulting firm. .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- | --- |
| 0 |  | targetassetallocation | 2016actualassetallocation | 2015actualassetallocation |
| 1 | debt securities | 72% ( 72 % ) | 72% ( 72 % ) | 72% ( 72 % ) |
| 2 | equity securities | 28 | 28 | 28 |
| 3 | total | 100% ( 100 % ) | 100% ( 100 % ) | 100% ( 100 % ) |

## Natural sign-convention case: question 218

Historical natural-record sign-convention case; retained assistant labels are visible and not independently re-adjudicated.

Source: `GPN/2010/page_87.pdf`. Question: what is the after-tax share-based compensation cost in 2010?

The table displays the tax benefit as a negative contra-expense; the trace subtracts its positive magnitude. This is the only question contributing Jev-only joint passes against strict signed-pointer matching. The packet does not validate a generalized sign-normalization rule.

| Run | Arm | Rendering | Saved repeat | Probability | Model-input hash prefix |
| --- | --- | --- | ---: | ---: | --- |
| g1-source-probability-v1 | natural | original | 0 | 0.93 | `213551b5eb5d` |
| g1-source-probability-v1 | natural | original | 1 | 0.93 | `19330eb02931` |

Repeat 0: The 2010 column identifies compensation expense 18.1 and tax-benefit magnitude 6.3. Subtracting that benefit yields after-tax expense 11.8. The cited benefit is displayed as a negative contra-expense; the magnitude convention is financially consistent although it fails the literal signed-number copying check.

Repeat 1: The 2010 column identifies compensation expense 18.1 and tax-benefit magnitude 6.3. Subtracting that benefit yields after-tax expense 11.8. The cited benefit is displayed as a negative contra-expense; the magnitude convention is financially consistent although it fails the literal signed-number copying check.

Exact natural state except source text, repeat 0:

```json
{
  "question": "what is the after-tax share-based compensation cost in 2010?",
  "requested_unit": "USD in the table's reported scale",
  "decimal_places": 1,
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD in the table's reported scale",
    "justification": "The share-based compensation cost for 2010 is 18.1 and the income tax benefit related to share-based compensation for 2010 is 6.3. The after-tax cost is the compensation cost minus the tax benefit.",
    "operands": [
      {
        "value": "18.1",
        "source_pointer": "/table/1/1",
        "quote": "$ 18.1"
      },
      {
        "value": "6.3",
        "source_pointer": "/table/2/1",
        "quote": "$ -6.3 ( 6.3 )"
      }
    ]
  },
  "executed_release_value": "11.8",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 18.1",
      "table_header": [
        "",
        "2010",
        "2009",
        "2008"
      ],
      "table_row": [
        "share-based compensation cost",
        "$ 18.1",
        "$ 14.6",
        "$ 13.8"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "$ -6.3 ( 6.3 )",
      "table_header": [
        "",
        "2010",
        "2009",
        "2008"
      ],
      "table_row": [
        "income tax benefit",
        "$ -6.3 ( 6.3 )",
        "$ -5.2 ( 5.2 )",
        "$ -4.9 ( 4.9 )"
      ]
    }
  ]
}
```

Exact natural state except source text, repeat 1:

```json
{
  "question": "what is the after-tax share-based compensation cost in 2010?",
  "requested_unit": "USD in the table's reported scale",
  "decimal_places": 1,
  "proposed_record": {
    "status": "ok",
    "operation": "subtract",
    "output_unit": "USD in the table's reported scale",
    "justification": "The share-based compensation cost for 2010 is 18.1 (from the table at /table/1/1) and the income tax benefit related to share-based compensation for 2010 is 6.3 (from the table at /table/2/1). The after-tax cost is the compensation cost minus the tax benefit.",
    "operands": [
      {
        "value": "18.1",
        "source_pointer": "/table/1/1",
        "quote": "$ 18.1"
      },
      {
        "value": "6.3",
        "source_pointer": "/table/2/1",
        "quote": "$ -6.3 ( 6.3 )"
      }
    ]
  },
  "executed_release_value": "11.8",
  "citation_locations": [
    {
      "operand_index": 0,
      "source_pointer": "/table/1/1",
      "referenced_text": "$ 18.1",
      "table_header": [
        "",
        "2010",
        "2009",
        "2008"
      ],
      "table_row": [
        "share-based compensation cost",
        "$ 18.1",
        "$ 14.6",
        "$ 13.8"
      ]
    },
    {
      "operand_index": 1,
      "source_pointer": "/table/2/1",
      "referenced_text": "$ -6.3 ( 6.3 )",
      "table_header": [
        "",
        "2010",
        "2009",
        "2008"
      ],
      "table_row": [
        "income tax benefit",
        "$ -6.3 ( 6.3 )",
        "$ -5.2 ( 5.2 )",
        "$ -4.9 ( 4.9 )"
      ]
    }
  ]
}
```

**Complete saved pre_text**

- `/pre_text/0`: notes to consolidated financial statements 2014 ( continued ) note 10 2014shareholders 2019 equity on april 23 , 2010 , our board of directors approved a share repurchase program that authorized the purchase of up to $ 100.0 million of global payments 2019 stock in the open market or as otherwise may be determined by us , subject to market conditions , business opportunities , and other factors .
- `/pre_text/1`: under this authorization , we repurchased 2382890 shares of our common stock at a cost of $ 100.0 million , or an average of $ 41.97 per share , including commissions .
- `/pre_text/2`: repurchased shares are held as treasury stock .
- `/pre_text/3`: in addition , we have $ 13.0 million remaining under the authorization from our original share repurchase program initiated during fiscal 2007 .
- `/pre_text/4`: these repurchased shares were retired and are available for future issuance .
- `/pre_text/5`: we did not repurchase shares under this plan in fiscal 2010 .
- `/pre_text/6`: this authorization has no expiration date and may be suspended or terminated at any time .
- `/pre_text/7`: note 11 2014share-based awards and options as of may 31 , 2010 , we have four share-based employee compensation plans .
- `/pre_text/8`: for all share-based awards granted after june 1 , 2006 , compensation expense is recognized on a straight-line basis .
- `/pre_text/9`: the fair value of share- based awards granted prior to june 1 , 2006 is amortized as compensation expense on an accelerated basis from the date of the grant .
- `/pre_text/10`: non-qualified stock options and restricted stock have been granted to officers , key employees and directors under the global payments inc .
- `/pre_text/11`: 2000 long-term incentive plan , as amended and restated ( the 201c2000 plan 201d ) , the global payments inc .
- `/pre_text/12`: amended and restated 2005 incentive plan ( the 201c2005 plan 201d ) , and an amended and restated 2000 non-employee director stock option plan ( the 201cdirector plan 201d ) ( collectively , the 201cplans 201d ) .
- `/pre_text/13`: effective with the adoption of the 2005 plan , there are no future grants under the 2000 plan .
- `/pre_text/14`: shares available for future grant as of may 31 , 2010 are 2.7 million for the 2005 plan and 0.4 million for the director plan .
- `/pre_text/15`: certain executives are also granted performance-based restricted stock units ( 201crsu 201ds ) .
- `/pre_text/16`: rsus represent the right to earn shares of global stock if certain performance measures are achieved during the grant year .
- `/pre_text/17`: the target number of rsus and target performance measures are set by our compensation committee .
- `/pre_text/18`: rsus are converted to a stock grant only if the company 2019s performance during the fiscal year exceeds pre-established goals the following table summarizes the share-based compensation cost charged to income for ( i ) all stock options granted , ( ii ) our employee stock purchase plan , and ( iii ) our restricted stock program .
- `/pre_text/19`: the total income tax benefit recognized for share-based compensation in the accompanying statements of income is also presented. .

**Complete saved post_text**

- `/post_text/0`: stock options stock options are granted at 100% ( 100 % ) of fair market value on the date of grant and have 10-year terms .
- `/post_text/1`: stock options granted vest one year after the date of grant with respect to 25% ( 25 % ) of the shares granted , an additional 25% ( 25 % ) after two years , an additional 25% ( 25 % ) after three years , and the remaining 25% ( 25 % ) after four years .
- `/post_text/2`: the plans provide for accelerated vesting under certain conditions .
- `/post_text/3`: we have historically issued new shares to satisfy the exercise of options. .

**Complete saved table (zero-based row and column indices)**

| Row | Column 0 | Column 1 | Column 2 | Column 3 |
| --- | --- | --- | --- | --- |
| 0 |  | 2010 | 2009 | 2008 |
| 1 | share-based compensation cost | $ 18.1 | $ 14.6 | $ 13.8 |
| 2 | income tax benefit | $ -6.3 ( 6.3 ) | $ -5.2 ( 5.2 ) | $ -4.9 ( 4.9 ) |

