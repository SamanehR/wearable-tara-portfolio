"""Generate aggregate evidence from local CycloneDX and Grype JSON files.
Never writes package names, versions, paths, or advisory identifiers.
"""
import argparse
import collections
import json
from pathlib import Path

def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def bom_summary(d):
    assert d['bomFormat'] == 'CycloneDX'
    components = d.get('components', [])
    return {'format': d['bomFormat'], 'spec_version': d['specVersion'],
            'top_level_component_entries': len(components)}

def summarize(full, production, scan):
    matches = scan['matches']
    return {'full_inventory': bom_summary(full),
            'production_inventory': bom_summary(production),
            'production_scan': {'scanner': scan['descriptor']['name'],
            'scanner_version': scan['descriptor']['version'],
            'match_entries': len(matches),
            'severity_counts': dict(sorted(collections.Counter(
                m['vulnerability'].get('severity', 'Unknown') for m in matches).items()))}}

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('full'); p.add_argument('production'); p.add_argument('scan')
    a = p.parse_args()
    print(json.dumps(summarize(load(a.full), load(a.production), load(a.scan)), indent=2))
