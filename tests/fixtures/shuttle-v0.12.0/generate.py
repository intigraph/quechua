"""Regenerate with PYTHONPATH pointing to an unmodified Shuttle v0.12.0 checkout.

Only registry reads are substituted. No writes, network calls or signing keys.
"""
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from shuttle import definitions, export, pinned_runs, vocabulary

ROOT = Path(__file__).parent
raw = dict(name='eph-task', version='1', initial='finished', terminal=['archived'],
           transitions=[dict(step='archive', **{'from': 'finished', 'to': 'archived'})])
base = dict(type='start', run='eph-demo', definition='eph-task', state='finished',
            at='2026-11-30T23:30:00-02:00', agent='tester', signature='a'*128)
for kind in ('unpinned', 'pinned'):
    rec = dict(base)
    if kind == 'pinned':
        rec.update(pinned_runs.dr.pin(raw, pinned_runs.dr.digest(raw), {}))
    with patch.object(pinned_runs.definitions, 'resolve', return_value=raw):
        body = export._knot_for(rec, 0)
    # Deployment window identity is not part of the public fixture contract.
    body['graph'] = 'https://example.org/window/shuttle/runs/2026-11'
    (ROOT / (kind + '.json')).write_text(json.dumps(dict(record=rec, export=body), indent=2)+'\n')
(ROOT / 'definition.ttl').write_text(definitions.turtle(raw) + '\n')
source = Path(vocabulary.__file__)
manifest = dict(source='https://github.com/intigraph/shuttle/tree/v0.12.0',
                commit='12d6ea1f0374d8de60b4d6e32e7fa44a9f52c138',
                vocabulary_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                owners=vocabulary._OWNERS)
(ROOT / 'owners.json').write_text(json.dumps(manifest, indent=2, sort_keys=True)+'\n')
