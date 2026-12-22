#!/usr/bin/env python3
"""Integrity checks for review records (organization v2.2 §6).

Reads, under a project directory, any of:
  references/sources.md   markdown table
  evidence/extraction.csv, evidence/units.csv, evidence/codebook.csv
  manifest.csv            columns file, sha256, note
Missing files are skipped. The script certifies nothing: it lists blocking
codes. Exit status 1 if any code is raised, 0 otherwise.
"""
import argparse
import csv
import hashlib
import sys
from pathlib import Path

STATES = ['identified', 'abstract_checked', 'full_text_located',
          'full_text_audited', 'second_reading_complete']
AUDITED = STATES.index('full_text_audited')
EMPTY = {'', 'pending', 'n/a', 'na', 'unknown'}


def blank(v):
    return (v or '').strip().lower() in EMPTY


def truthy(v):
    return (v or '').strip().lower() in {'yes', 'y', 'true', '1'}


def read_csv(path):
    if not path.is_file():
        return []
    with path.open(newline='', encoding='utf-8-sig') as f:
        return [{(k or '').strip(): (v or '').strip() for k, v in r.items()}
                for r in csv.DictReader(f)]


def read_md_table(path):
    if not path.is_file():
        return []
    rows, header = [], None
    for line in path.read_text(encoding='utf-8-sig').splitlines():
        s = line.strip()
        if not s.startswith('|'):
            header = None
            continue
        cells = [c.strip().strip('`') for c in s.strip('|').split('|')]
        if header is None:
            header = cells
        elif all(set(c) <= set('-: ') for c in cells):
            continue
        else:
            rows.append(dict(zip(header, cells)))
    return rows


def sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def norm(v):
    return ' '.join((v or '').lower().split())


def check(root):
    root = Path(root)
    out = []

    def add(code, where, msg):
        out.append((code, where, msg))

    sources = read_md_table(root / 'references' / 'sources.md')
    extraction = read_csv(root / 'evidence' / 'extraction.csv')
    units = read_csv(root / 'evidence' / 'units.csv')
    codebook = read_csv(root / 'evidence' / 'codebook.csv')
    manifest = read_csv(root / 'manifest.csv')

    # verification labels, conflicts, duplicates, cited files
    states = {}
    dois = {}
    for i, r in enumerate(sources, 1):
        where = f'sources.md row {i}'
        sid = r.get('source_id', '')
        st = norm(r.get('verification_state'))
        if st and st not in STATES:
            add('STATE_UNKNOWN', where, f'unrecognized verification_state "{st}"')
        rank = STATES.index(st) if st in STATES else -1
        if not blank(r.get('label')):
            missing = [k for k in ('locator', 'verifier', 'check_scope')
                       if blank(r.get(k))]
            if rank < AUDITED or missing:
                why = ('state below full_text_audited' if rank < AUDITED else '')
                if missing:
                    why = (why + '; ' if why else '') + 'empty ' + ', '.join(missing)
                add('LABEL_WITHOUT_RECORD', where,
                    f'{sid} labelled "{r["label"]}": {why}')
        states.setdefault((sid, r.get('claim_id', '')), set()).add(st)
        if norm(r.get('conflict_status')) in {'open', 'conflict'}:
            add('STATUS_CONFLICT', where, f'{sid}: conflict_status is open')
        d = norm(r.get('doi'))
        if d:
            dois.setdefault(d, {})[sid] = {x.strip() for x in
                                           (r.get('duplicate_of') or '').replace(',', ';').split(';')
                                           if x.strip()}
        f = r.get('file', '')
        if not blank(f) and not (root / f).is_file():
            add('FILE_MISSING', where, f'{sid}: cited file {f} not found')
    for (sid, claim), s in states.items():
        if len(s - {''}) > 1:
            add('STATUS_CONFLICT', 'sources.md',
                f'{sid}/{claim or "-"}: states {sorted(s - {""})}')
    for d, ids in dois.items():
        # resolved when all but at most one id declare duplicate_of within the group
        undeclared = [i for i, dup in ids.items() if not (dup & set(ids))]
        if len(ids) > 1 and len(undeclared) > 1:
            add('DUPLICATE_POSSIBLE', 'sources.md',
                f'DOI {d} under source_ids {sorted(ids)}')

    # units
    unit_ids = {r.get('unit_id') for r in units}
    for i, r in enumerate(units, 1):
        if blank(r.get('study_id')):
            add('UNIT_UNLINKED', f'units.csv row {i}', f'{r.get("unit_id")}: no study_id')
    by_sample = {}
    for r in units:
        k = norm(r.get('sample'))
        if k:
            by_sample.setdefault(k, []).append(r)
    for k, rs in by_sample.items():
        for a in range(len(rs)):
            for b in range(a + 1, len(rs)):
                ua, ub = rs[a].get('unit_id'), rs[b].get('unit_id')
                sa = norm(rs[a].get('shares_with'))
                sb = norm(rs[b].get('shares_with'))
                if ub.lower() not in sa and ua.lower() not in sb:
                    add('DUPLICATE_POSSIBLE', 'units.csv',
                        f'units {ua} and {ub} share sample "{k}" without shares_with')

    # extraction
    coded = {norm(r.get('variable')): r for r in codebook}
    for i, r in enumerate(extraction, 1):
        where = f'extraction.csv row {i}'
        uid = r.get('unit_id')
        if blank(uid) or (units and uid not in unit_ids):
            add('UNIT_UNLINKED', where, f'{r.get("study_id")}/{r.get("field")}: unit_id "{uid}"')
        if truthy(r.get('quantitative')):
            if blank(r.get('denominator')) or blank(r.get('locator')):
                add('DENOMINATOR_MISSING', where,
                    f'{r.get("study_id")}/{r.get("field")}: denominator or locator empty')
        if truthy(r.get('coded')):
            cb = coded.get(norm(r.get('field')))
            if cb is None or blank(cb.get('direction')) or blank(cb.get('source')):
                add('DIRECTION_UNSTATED', where,
                    f'{r.get("field")}: no codebook entry with direction and source')

    # manifest
    for i, r in enumerate(manifest, 1):
        where = f'manifest.csv row {i}'
        p = root / r.get('file', '')
        if not p.is_file():
            add('FILE_MISSING', where, f'{r.get("file")} not found')
        elif r.get('sha256', '').lower() != sha256(p) and blank(r.get('note')):
            add('HASH_STALE', where, f'{r.get("file")}: hash differs, no note')
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('project', help='review project directory')
    args = ap.parse_args(argv)
    findings = check(args.project)
    for code, where, msg in findings:
        print(f'{code}\t{where}\t{msg}')
    print(f'{len(findings)} finding(s)')
    return 1 if findings else 0


if __name__ == '__main__':
    sys.exit(main())
