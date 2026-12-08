from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1] / 'fixtures'

def check(root=ROOT):
    expected = json.loads((root / 'expected.json').read_text())
    data = {name: [json.loads(line) for line in (root/name).read_text().splitlines() if line.strip()] for name in expected}
    if any(len(data[name]) != count for name,count in expected.items()):
        raise ValueError('Fixture count mismatch')
    if not any(e.get('alert',{}).get('signature_id') == 9900001 for e in data['suricata.jsonl']):
        raise ValueError('Suricata marker absent')
    if not any(e.get('rule') == '1:9900001:1' for e in data['snort.jsonl']):
        raise ValueError('Snort marker absent')
    if not any(e.get('id.resp_p') == 41000 for e in data['zeek.jsonl']):
        raise ValueError('Zeek reference connection absent')
    return {k:len(v) for k,v in data.items()}

if __name__ == '__main__':
    print('Synthetic fixture checks passed:', check())
