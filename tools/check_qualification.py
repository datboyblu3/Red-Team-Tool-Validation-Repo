import json, sys
from pathlib import Path

CATALOG = Path(__file__).resolve().parents[1] / 'qualification/catalog.json'
STATUSES = {'PASS','FAIL','BLOCKED','INCONCLUSIVE','NOT_RUN','N/A'}

def evaluate(record, catalog):
    issues = []
    expected = {c['id']:c for c in catalog}
    rows = record['results']
    ids = [r['id'] for r in rows]
    if len(ids) != len(set(ids)) or set(ids) != set(expected):
        issues.append('Missing, duplicate or unknown test IDs')
    for r in rows:
        ident, status = r['id'], r['status']
        if ident not in expected or status not in STATUSES:
            issues.append(f'{ident}: invalid ID or status'); continue
        refs = r.get('evidence', [])
        if status == 'PASS':
            if not isinstance(refs,list) or not refs or not all(isinstance(x,str) and x.strip() for x in refs):
                issues.append(f'{ident}: evidence required')
        elif status == 'N/A' and expected[ident]['optional']:
            if not r.get('notes','').strip() or not r.get('na_approved_by','').strip():
                issues.append(f'{ident}: N/A reason and reviewer required')
        else:
            issues.append(f'{ident}: {status} blocks eligibility')
    for field in ('range_id','profile','revision','reviewer'):
        if not isinstance(record.get(field),str) or not record[field].strip(): issues.append(f'{field} required')
    if record.get('review_decision') != 'ACCEPTED': issues.append('Independent review not accepted')
    return issues

if __name__ == '__main__':
    try:
        if len(sys.argv)!=2: raise ValueError('Usage: check_qualification.py results.json')
        issues=evaluate(json.loads(Path(sys.argv[1]).read_text()),json.loads(CATALOG.read_text()))
    except (OSError,ValueError,KeyError,TypeError,AttributeError) as e:
        print(f'Invalid record: {e}',file=sys.stderr); sys.exit(2)
    print('\n'.join(issues) if issues else 'Record complete; evidence and actual qualification require independent verification.')
    sys.exit(bool(issues))
