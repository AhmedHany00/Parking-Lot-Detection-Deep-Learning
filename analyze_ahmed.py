import json
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('ahmedhany236295_DL_20epoch.ipynb', encoding='utf-8') as f:
    nb = json.load(f)

print(f'Total cells: {len(nb["cells"])}')
print()
for i, c in enumerate(nb['cells']):
    try:
        src = ''.join(c['source'])[:100].replace('\n', ' ').encode('ascii', errors='replace').decode('ascii')
    except Exception:
        src = '[error]'
    print(f'Cell {i:3d} [{c["cell_type"]:8s}]: {src}')
