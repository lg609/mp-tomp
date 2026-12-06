"""Offline regression tests in an isolated directory. No Office session required."""
from common import *
import sys, subprocess, unittest, json
import pymupdf as pdf

class Workflow(unittest.TestCase):
    def run_tool(self,name,*args,ok=True):
        r=subprocess.run([sys.executable,str(BASE/'scripts'/(name+'.py')),*args],capture_output=True,env={**os.environ,'PYTHONUTF8':'1'})
        self.assertEqual(r.returncode==0,ok,(r.stdout,r.stderr))
        return r.stdout.decode()
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.old=Path.cwd()
        os.chdir(self.tmp.name)
        self.run_tool('init_thesis_project','.')
    def tearDown(self):
        os.chdir(self.old)
        self.tmp.cleanup()
    def test_init_and_raw(self):
        f=Path('config/thesis.mplstyle')
        f.write_text('custom')
        self.run_tool('init_thesis_project','.')
        self.assertEqual(f.read_text(),'custom')
        raw=Path('raw.csv')
        raw.write_text('t,v\n0,1\n10,2\n10,\n5,3\n')
        h=digest(raw)
        report=json.loads(self.run_tool('audit_samples',raw,'--time','t','--unit','ms'))
        self.assertEqual((report['repeated_timestamps'],report['backward_steps'],report['missing']['v']),(1,1,1))
        for n in ['001','002']:
            self.run_tool('register_experiment','ELE','--date','2026-12-06','--purpose','test','--raw',raw)
            target=Path('05-experiments/raw_data/ELE_20261206_'+n)/raw
            self.assertEqual(digest(target),h)
        self.assertEqual(digest(raw),h)
    def test_export(self):
        with pdf.open() as d:
            page=d.new_page()
            page.insert_text((80,100),'Test')
            page.draw_line((80,105),(200,105))
            d.save('test.pdf')
        key='fig_test'
        self.run_tool('update_figure_index',key,'source_file=test.pdf','evidence_type=demo','notes=keep')
        self.run_tool('export_figures','--all','--svg','text','--width','8','--dpi','300')
        row=table()[1][0]
        self.assertIn('<text',Path(row['svg_path']).read_text(encoding='utf-8'))
        self.assertLess(pdf.open(row['pdf_path'])[0].rect.height,100)
        self.run_tool('export_figures','--all','--svg','path')
        new=table()[1][0]
        self.assertNotEqual(row['version'],new['version'])
        self.assertTrue(Path(row['pdf_path']).exists())
        self.assertEqual(new['notes'],'keep')
        self.run_tool('validate_figures',key)
        Path('test.pdf').write_bytes(b'changed')
        self.run_tool('validate_figures',key,ok=False)
        self.run_tool('export_figures','--ids','unknown',ok=False)

if __name__=='__main__': unittest.main()
