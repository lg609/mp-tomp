"""Offline checks for invalid downloads, title mapping, resume and failure isolation."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'analysis'))
import literature_fetch as f
import unittest
from unittest.mock import patch
from tempfile import TemporaryDirectory

class LiteratureTests(unittest.TestCase):
    def test_html_and_truncated_pdf_rejected(self):
        for data in (b'<html>login</html>', b'%PDF-1.7\ntruncated'):
            with self.assertRaises(ValueError):
                f.inspect(data)

    def test_title_and_author_mapping(self):
        self.assertTrue(f.match('A New Approach to Time-Optimal Path Parameterization', 'Pham', 'A New Approach to Time-Optimal Path Parameterization\nHung Pham'))
        self.assertFalse(f.match('Minimum Time Learning Model Predictive Control', 'Rosolia', 'Gaussian primes in almost all narrow sectors\nHuang'))
        self.assertFalse(f.match('Minimum Time Learning Model Predictive Control', 'Rosolia', 'Minimum Time Learning Model Predictive Control\nUnknown'))

    def test_pdf_page_count(self):
        with f.pdf.open() as d:
            d.new_page().insert_text((40,40), 'Test document')
            d.new_page().insert_text((40,40), 'End')
            self.assertEqual(f.inspect(d.tobytes())[0], 2)

    def test_resume_verifies_hash_without_network(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp); cache=root/'cache'; body=b'local checkpoint'
            (root/'file.pdf').write_bytes(body)
            f.save(cache/'D05.json',dict(path='file.pdf',sha256=f.sha(body)))
            with patch.object(f,'R',root),patch.object(f,'C',cache),patch.object(f,'get',side_effect=AssertionError('unexpected network')):
                f.fetch('D05')

    def test_batch_continues_after_one_failure(self):
        visited=[]
        def worker(i):
            visited.append(i)
            if i=='D05':raise ValueError('test failure')
        with TemporaryDirectory() as tmp,patch.object(f,'C',Path(tmp)),patch.object(f,'fetch',side_effect=worker),patch.object(sys,'argv',['fetch','--ids','D05','D07','--workers','1']):
            f.main()
            self.assertEqual(visited,['D05','D07'])
            self.assertEqual(f.load(Path(tmp)/'D05.json')['events'][-1][0],'worker')

if __name__=='__main__':unittest.main()
