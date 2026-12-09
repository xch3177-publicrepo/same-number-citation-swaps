#!/usr/bin/env python3
"""Verify the self-contained inspection packet with the standard library."""
from pathlib import Path
from decimal import Decimal
import hashlib
import json
ROOT = Path(__file__).resolve().parent
read=lambda p:json.loads((ROOT/p).read_text())
for entry in read('checksums.json')['files']:
    assert hashlib.sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256'], entry['path']
index=read('model-input-index.json'); probabilities=read('probabilities.json')
assert len(index)==len(probabilities['cell_means'])==144
assert len(probabilities['readings'])==288
readings={x['record_id']:x for x in probabilities['readings']}
assert len(readings)==288
assert len(read('cases.json'))==len(read('case-records.json'))==len(read('reviewer-labels.json')['cases'])==36
for entry in index:
    data=(ROOT/entry['path']).read_bytes()
    assert hashlib.sha256(data).hexdigest()==entry['state_utf8_sha256']
    assert isinstance(json.loads(data),dict)
    assert len(entry['record_ids'])==2
for cell in probabilities['cell_means']:
    values=[readings[r]['probability_decimal_string'] for r in cell['record_ids']]
    assert values==cell['probabilities']
    assert sum(map(Decimal,values))/2==Decimal(cell['mean'])
analysis={x['item_id']:x for x in read('analysis.json')['cases']}
for case in read('reviewer-labels.json')['cases']:
    assert case['labels']==analysis[case['item_id']]['reviewer_labels']
print('Verified all packet checksums, 36 cases, 144 input cells, 288 readings, 144 Decimal means, and 72 mapped arm labels.')
