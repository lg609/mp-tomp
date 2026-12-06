from common import *
import argparse
p=argparse.ArgumentParser(description='Register a source or patch named fields. Quote crop as left,top,right,bottom normalized fractions.')
p.add_argument('figure_id',type=check_id)
p.add_argument('fields',nargs='+',metavar='field=value')
a=p.parse_args()
root()
fields,rows=table()
patch=dict(x.split('=',1) for x in a.fields)
if set(patch)-set(fields) or 'figure_id' in patch: p.error('Unknown or immutable field')
old=next((r for r in rows if r['figure_id']==a.figure_id),{})
item={**old,**patch}
if not Path(item.get('source_file','')).is_file() or not item.get('evidence_type'): p.error('Require existing source_file and evidence_type')
if set(patch)&{'source_file','source_slide','crop','recommended_width_cm','data_source','script_path','dpi','svg_mode'}:
    patch.update(status='待导出')
put(INDEX,'figure_id',dict(patch,figure_id=a.figure_id,updated_at=now()))
print(a.figure_id)
