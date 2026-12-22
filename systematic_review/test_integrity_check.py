import importlib.util
import hashlib
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('ic', Path(__file__).with_name('integrity_check.py'))
ic = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ic)

SRC_HEAD = ('| source_id | claim_id | doi | file | locator | verification_state | '
            'check_scope | verifier | label | conflict_status |\n'
            '|---|---|---|---|---|---|---|---|---|---|\n')


def build(files):
    d = tempfile.TemporaryDirectory()
    for rel, text in files.items():
        p = Path(d.name) / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding='utf-8')
    return d


def codes(d):
    return sorted(c for c, _, _ in ic.check(d.name))


class Integrity(unittest.TestCase):
    def test_clean(self):
        d = build({
            'references/sources.md': SRC_HEAD + '| S1 | C1 | 10.1/a | | p.3 T2 | full_text_audited | all numbers | AB | audited | |\n',
            'evidence/units.csv': 'unit_id,study_id,sample,shares_with\nU1,S1,cohort A,\n',
            'evidence/extraction.csv': 'study_id,unit_id,field,locator,denominator,quantitative,coded\nS1,U1,n,p.3,100,yes,\n',
        })
        self.assertEqual(codes(d), [])

    def test_label_without_record(self):
        d = build({'references/sources.md': SRC_HEAD +
                   '| S1 | C1 | | | abstract | abstract_checked | | | P1 | |\n'})
        self.assertEqual(codes(d), ['LABEL_WITHOUT_RECORD'])

    def test_label_with_empty_verifier(self):
        d = build({'references/sources.md': SRC_HEAD +
                   '| S1 | C1 | | | p.2 | full_text_audited | all | | audited | |\n'})
        self.assertEqual(codes(d), ['LABEL_WITHOUT_RECORD'])

    def test_unlabelled_low_state_is_fine(self):
        d = build({'references/sources.md': SRC_HEAD +
                   '| S1 | C1 | | | | identified | | | | |\n'})
        self.assertEqual(codes(d), [])

    def test_status_conflict(self):
        d = build({'references/sources.md': SRC_HEAD +
                   '| S1 | C1 | | | p.1 | identified | | | | |\n'
                   '| S1 | C1 | | | p.1 | full_text_audited | all | AB | | |\n'})
        self.assertEqual(codes(d), ['STATUS_CONFLICT'])

    def test_open_conflict_status(self):
        d = build({'references/sources.md': SRC_HEAD +
                   '| S1 | C1 | | | | identified | | | | open |\n'})
        self.assertEqual(codes(d), ['STATUS_CONFLICT'])

    def test_duplicate_doi_and_sample(self):
        d = build({
            'references/sources.md': SRC_HEAD +
            '| S1 | C1 | 10.1/a | | | identified | | | | |\n'
            '| S2 | C1 | 10.1/A | | | identified | | | | |\n',
            'evidence/units.csv': 'unit_id,study_id,sample,shares_with\nU1,S1,Cohort A,\nU2,S2,cohort a,\n',
        })
        self.assertEqual(codes(d), ['DUPLICATE_POSSIBLE', 'DUPLICATE_POSSIBLE'])

    def test_duplicate_doi_declared(self):
        head = SRC_HEAD.replace('| label |', '| duplicate_of | label |').replace('|---|---|---|---|---|---|---|---|---|---|', '|---|---|---|---|---|---|---|---|---|---|---|')
        d = build({'references/sources.md': head +
                   '| S1 | | 10.1/a | | | identified | | | | | |\n'
                   '| S2 | | 10.1/a | | | identified | | | S1 | | |\n'})
        self.assertEqual(codes(d), [])

    def test_shared_sample_declared(self):
        d = build({'evidence/units.csv':
                   'unit_id,study_id,sample,shares_with\nU1,S1,cohort a,U2\nU2,S2,cohort a,\n'})
        self.assertEqual(codes(d), [])

    def test_unit_unlinked(self):
        d = build({
            'evidence/units.csv': 'unit_id,study_id,sample,shares_with\nU1,,x,\n',
            'evidence/extraction.csv': 'study_id,unit_id,field\nS1,U9,n\nS1,,m\n',
        })
        self.assertEqual(codes(d), ['UNIT_UNLINKED'] * 3)

    def test_denominator_missing(self):
        d = build({'evidence/extraction.csv':
                   'study_id,unit_id,field,locator,denominator,quantitative\nS1,U1,n,p.3,,yes\nS1,U1,m,p.3,,\n'})
        self.assertEqual(codes(d), ['DENOMINATOR_MISSING'])

    def test_direction_unstated(self):
        d = build({
            'evidence/units.csv': 'unit_id,study_id,sample,shares_with\nU1,S1,x,\n',
            'evidence/extraction.csv': 'study_id,unit_id,field,coded\nS1,U1,blinding,yes\n',
            'evidence/codebook.csv': 'variable,direction,source\nblinding,,\n',
        })
        self.assertEqual(codes(d), ['DIRECTION_UNSTATED'])

    def test_direction_stated(self):
        d = build({
            'evidence/units.csv': 'unit_id,study_id,sample,shares_with\nU1,S1,x,\n',
            'evidence/extraction.csv': 'study_id,unit_id,field,coded\nS1,U1,blinding,yes\n',
            'evidence/codebook.csv': 'variable,direction,source\nblinding,higher = more blinded,Table 4\n',
        })
        self.assertEqual(codes(d), [])

    def test_file_missing_and_hash_stale(self):
        good = hashlib.sha256(b'abc').hexdigest()
        d = build({
            'a.txt': 'abc', 'b.txt': 'changed',
            'manifest.csv': f'file,sha256,note\na.txt,{good},\nb.txt,{good},\nb.txt,{good},edited after review\nc.txt,{good},\n',
            'references/sources.md': SRC_HEAD + '| S1 | C1 | | gone.pdf | | identified | | | | |\n',
        })
        self.assertEqual(codes(d), ['FILE_MISSING', 'FILE_MISSING', 'HASH_STALE'])

    def test_missing_inputs_skipped(self):
        d = build({'README.md': 'x'})
        self.assertEqual(codes(d), [])

    def test_exit_status(self):
        d = build({'references/sources.md': SRC_HEAD + '| S1 | C1 | | | | identified | | | P1 | |\n'})
        self.assertEqual(ic.main([d.name]), 1)
        d2 = build({'README.md': 'x'})
        self.assertEqual(ic.main([d2.name]), 0)


if __name__ == '__main__':
    unittest.main()
