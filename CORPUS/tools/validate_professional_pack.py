#!/usr/bin/env python3
from pathlib import Path
import json, sys, zipfile
try:
    import yaml
except Exception:
    yaml = None
root = Path(__file__).resolve().parents[1]
bad=[]
json_count=0
yaml_count=0
for p in root.rglob('*'):
    if p.is_file() and p.suffix == '.json':
        json_count += 1
        try: json.loads(p.read_text())
        except Exception as e: bad.append((str(p.relative_to(root)), str(e)))
    if p.is_file() and p.suffix in {'.yaml','.yml'} and yaml:
        yaml_count += 1
        try: yaml.safe_load(p.read_text())
        except Exception as e: bad.append((str(p.relative_to(root)), str(e)))
print(f'json_files={json_count}')
print(f'yaml_files={yaml_count}')
if bad:
    print('BAD')
    for b in bad: print(b)
    sys.exit(1)
print('OK')
