"""Generate isolated examples only, never register them in the production index."""
from common import *
import argparse, subprocess, sys, json
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('directory',type=Path,help='New empty test directory')
a=p.parse_args()
a.directory.mkdir(parents=True,exist_ok=False)
os.chdir(a.directory)
scripts=BASE/'scripts'
subprocess.run([sys.executable,str(scripts/'init_thesis_project.py'),'.'],check=True)
os.environ['MPLCONFIGDIR']=str(Path('.mpl-cache').resolve())
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import fontManager

import numpy as np
from pptx import Presentation
from pptx.util import Cm,Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR
from pptx.dml.color import RGBColor
style=config('config/figure_style.yaml')
colors=style['colors']
available={f.name:f.fname for f in fontManager.ttflist}
fonts={}
for role,options in style['fonts'].items():
    name=next((x for x in options if x in available),None)
    if not name: raise RuntimeError('Install a font for '+role)
    fonts[role]=name
    print(role,options[0],'->',name)
Path('fonts.json').write_text(json.dumps(fonts,ensure_ascii=False),encoding='utf-8')
plt.style.use('config/thesis.mplstyle')
mpl.rcParams['font.family']=[fonts['latin'],fonts['chinese']]
mpl.rcParams['mathtext.fontset']='custom'
for k,suffix in [('rm',''),('it',':italic'),('bf',':bold')]: mpl.rcParams['mathtext.'+k]=fonts['latin']+suffix
t=np.linspace(0,2,201)
q=np.sin(np.pi*t/2)**2
np.savetxt('example.csv',np.c_[t,q,0.75*q],delimiter=',',header='time_s,speed_a_rad_s,speed_b_rad_s',comments='')
fig,ax=plt.subplots(figsize=(15/2.54,7/2.54))
fig.subplots_adjust(left=.15,right=.96,bottom=.21,top=.95)
ax.plot(t,q,label='假设算例甲',markevery=20,color=colors['dynamics'])
ax.plot(t,.75*q,label='假设算例乙',markevery=20,color=colors['dynamics'])
ax.set_ylim(-.04,1.09)
# Separate bilingual runs so mathtext never substitutes missing Chinese glyphs.
for x,y,rot,cn,var,unit in [(.55,.062,0,'时间','t',' / s'),(.054,.58,90,'角速度','ω',' / (rad/s)')]:
    fig.text(x,y,cn+' ',fontfamily=fonts['chinese'],ha='right',va='center',rotation=rot,rotation_mode='anchor')
    sym=fig.text(x,y,var,fontfamily=fonts['latin'],fontstyle='italic',ha='left',va='center',rotation=rot,rotation_mode='anchor')
    fig.canvas.draw()
    bb=sym.get_window_extent().transformed(fig.transFigure.inverted())
    fig.text(x+(0 if rot else bb.width),y+(bb.height if rot else 0),unit,fontfamily=fonts['latin'],ha='left',va='center',rotation=rot,rotation_mode='anchor')
ax.legend(loc='upper right')
fig.savefig('curve.pdf')
plt.close(fig)
deck=Presentation()
deck.slide_width=Cm(15)
deck.slide_height=Cm(4.8)
slide=deck.slides.add_slide(deck.slide_layouts[6])
def box(shape,x,y,w,h,txt,color):
    s=slide.shapes.add_shape(shape,Cm(x),Cm(y),Cm(w),Cm(h))
    s.fill.solid()
    s.fill.fore_color.rgb=RGBColor.from_string(colors[color][1:])
    s.line.fill.background()
    from pptx.oxml.xmlchemy import OxmlElement
    s._element.spPr.append(OxmlElement('a:effectLst'))
    if txt:
        f=s.text_frame
        f.vertical_anchor=MSO_ANCHOR.MIDDLE
        f.margin_left=f.margin_right=0
        para=f.paragraphs[0]
        para.alignment=PP_ALIGN.CENTER
        run=para.add_run()
        run.text=txt
        run.font.name=fonts['latin']
        run.font.size=Pt(10.5)
        run.font.color.rgb=RGBColor.from_string('FFFFFF')
        ea=OxmlElement('a:ea')
        ea.set('typeface',fonts['chinese'])
        run._r.get_or_add_rPr().append(ea)
box(MSO_SHAPE.RECTANGLE,0,0,15,1,'汇报标题（导出时裁去）','theory')
for i,(label,color) in enumerate([('给定路径与边界条件','dynamics'),('构建动态可行域','vibration'),('求解并核验时间参数','theory')]):
    box(MSO_SHAPE.RECTANGLE,.25+5.15*i,2.15,4.2,1.35,label,color)
    if i<2: box(MSO_SHAPE.RIGHT_ARROW,4.55+5.15*i,2.65,.75,.35,'','secondary')
hidden=deck.slides.add_slide(deck.slide_layouts[6])
hidden._element.set('show','0')
deck.save('flow.pptx')
for key,title,src,n,kind,ev,crop in [
('fig_demo_flow','路径时间参数化流程（理论示意）','flow.pptx',1,'流程图','理论示意','0,0.25,1,1'),
('fig_demo_hidden','隐藏测试','flow.pptx',2,'流程图','理论示意',''),
('fig_demo_curve','角速度对比（假设算例）','curve.pdf',1,'曲线','假设算例','')]:
    put(INDEX,'figure_id',dict(figure_id=key,title_cn=title,source_file=src,source_slide=n,figure_type=kind,evidence_type=ev,crop=crop,script_path=str(Path(__file__).resolve()),data_source='example.csv' if kind=='曲线' else '',status='待导出'))
print(Path.cwd())

