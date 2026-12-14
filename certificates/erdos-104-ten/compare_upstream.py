"""Run the published checker on the independently generated records, if present."""
import hashlib
import json
from pathlib import Path
from time import monotonic

upstream = Path('scratch/fransys/rhombus.py')
payload = upstream.read_bytes()
digest = hashlib.sha1(b'blob '+str(len(payload)).encode()+b'\0'+payload).hexdigest()
if digest != '3dde228f0c3ce10a12b03587a54c10bb2b240ed4':
    raise SystemExit("Unrecognized copy of published checker")
functions = {}
exec(compile(payload, str(upstream), 'exec'), functions)
print("fransys-code/unit-circles-nine-points rhombus.py blob", digest)
begin = monotonic()
bad = []
data = [json.loads(s) for s in Path('n10m26.jsonl').read_text().splitlines()]
for index, s in enumerate(data):
    if not functions['passes'](10, s):
        bad.append(index)
    if index%100==99:
        print(index+1, "checked", len(bad), "rejected", round(monotonic()-begin,2), "s")
print(len(data), "checked", len(bad), "rejected", round(monotonic()-begin,2), "s")
if bad or len(data)!=1266:
    raise SystemExit(f"Unexpected result. Rejected indices {bad}")
