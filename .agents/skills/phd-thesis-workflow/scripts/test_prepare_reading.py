"""Offline checks for ID routing, evidence identity and missing-fulltext behavior."""
import csv
import json
import tempfile
import unittest
from pathlib import Path
from prepare_reading import resolve, inside


class ReadingContextTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        self.lib=self.root/'03-literature'
        self.lib.mkdir()
        self.rows=[dict(id='handoff-v1.1-D05',ref_id='D05',priority='P0',title='Test',pdf_path='',sha256='')]
        self.write_rows()

    def tearDown(self):
        self.tmp.cleanup()

    def write_rows(self):
        with (self.lib/'reference_index.csv').open('w',encoding='utf8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(self.rows[0]));w.writeheader();w.writerows(self.rows)

    def test_short_and_long_id(self):
        self.assertEqual(resolve(self.root,'D05')['ref_id'],resolve(self.root,'handoff-v1.1-D05')['ref_id'])

    def test_missing_fulltext_has_no_extracted_pages(self):
        x=resolve(self.root,'D05',True)
        self.assertEqual(x['pdf_status'],'missing');self.assertEqual(x['pages'],[])

    def test_hash_mismatch_never_extracts(self):
        p=self.lib/'test.pdf';p.write_bytes(b'not a PDF')
        self.rows[0].update(pdf_path='test.pdf',sha256='invalid');self.write_rows()
        x=resolve(self.root,'D05',True)
        self.assertEqual(x['pdf_status'],'hash_mismatch');self.assertEqual(x['pages'],[])

    def test_duplicate_id_requires_resolution(self):
        self.rows.append(dict(self.rows[0]));self.write_rows()
        with self.assertRaises(ValueError):resolve(self.root,'D05')

    def test_paths_stay_in_library(self):
        with self.assertRaises(ValueError):inside(self.lib,'../external.pdf')


if __name__=='__main__':unittest.main()
