"""Read-only acceptance of declared limits, separate from provider success."""

from pathlib import Path

from lib.common import dump_json
from lib.evals.cases import count_checks, select
from lib.evals.records import CONDITIONS, read_record, record_name, response_matches, subject_error
from lib.evals.runtime import snapshot_cases


def check_counts(out, conditions=CONDITIONS, wanted=()):
    out = Path(out)
    conditions = tuple(dict.fromkeys(conditions))
    if not conditions or set(conditions) - set(CONDITIONS):
        raise ValueError('Select at least one known condition')
    items = select(snapshot_cases(out), wanted)
    manifest = read_record(out / 'manifest.json')
    rows = []
    for item in items:
        for condition in conditions:
            path = out / 'responses' / condition / record_name(item['key'])
            record = read_record(path)
            checks = []
            if not path.exists():
                status = 'not_run'
            elif subject_error(record):
                status = 'subject_error'
            elif not response_matches(record, item, condition, manifest):
                status = 'provenance_error'
            elif not item['case'].get('count_checks'):
                status = 'unconfigured'
            else:
                # Recompute from frozen constraints and the final stored response;
                # never trust a saved count or a judge's estimate.
                checks = count_checks(item, record['response'])
                states = {check['status'] for check in checks}
                status = ('fail' if 'fail' in states else
                          'unverified' if 'unverified' in states else 'pass')
            rows.append({'key': item['key'], 'condition': condition,
                         'status': status, 'checks': checks})
    return {
        'passed': bool(rows) and all(row['status'] == 'pass' for row in rows),
        'selected_cases': len(items),
        'conditions': list(conditions),
        'rows': rows,
        'scope': 'Declared count limits on selected frozen cases and conditions only. '
                 'No judgment of fidelity, reader benefit, artifact layout or overall readiness.',
    }


def count_gate(args):
    result = check_counts(args.out, args.conditions, args.cases)
    print(dump_json(result))
    return result['passed']
