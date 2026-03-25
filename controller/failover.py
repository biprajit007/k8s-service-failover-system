import json, urllib.request
from pathlib import Path

services = {
    'primary': 'http://localhost:8081/health',
    'backup': 'http://localhost:8082/health'
}
status = {}
for name, url in services.items():
    try:
        urllib.request.urlopen(url, timeout=1)
        status[name] = 'healthy'
    except Exception:
        status[name] = 'down'
active = 'primary' if status['primary'] == 'healthy' else 'backup'
out = Path(__file__).resolve().parents[1] / 'state' / 'routing.json'
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps({'status': status, 'active_service': active}, indent=2))
print(out.read_text())
