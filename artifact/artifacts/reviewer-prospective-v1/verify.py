"""Verify package file hashes using only the Python standard library."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
expected = json.loads((root / "SHA256SUMS.json").read_text())
for name, value in expected.items():
    path = root / name
    if path.parent != root or hashlib.sha256(path.read_bytes()).hexdigest() != value:
        raise SystemExit("Hash mismatch: " + name)
print("Verified", len(expected), "packaged files; hashes identify bytes, not scientific correctness.")
