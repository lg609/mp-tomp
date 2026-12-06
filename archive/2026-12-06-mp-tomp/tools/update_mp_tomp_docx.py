from pathlib import Path
import zipfile,copy,json
from lxml import etree as E
R=Path.cwd();src=next((R/'01-thesis/drafts').glob('*V0.1.docx'));dst=R/'01-thesis/drafts/MP-TOMP_博士学位论文_V0.2.docx';assert not dst.exists()
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
with zipfile.ZipFile(src) as z:
 root=E.fromstring(z.read('word/document.xml'));count=0
 for t in root.xpath('//w:t',namespaces=ns):
  if t.text=='高性能协作机器人多物理约束':t.text='协作机器人多物理约束';count+=1
  elif t.text=='时间最优运动规划研究':t.text='时间最优运动规划方法研究';count+=1
  elif t.text and '研究写作初稿  V0.1' in t.text:t.text=t.text.replace('V0.1','V0.2')
 for p in root.xpath('//w:body/w:p',namespaces=ns):
  text=''.join(p.xpath('.//w:t/text()',namespaces=ns))
  if text.startswith('协作机器人高速作业过程中'):
   nodes=p.xpath('.//w:t',namespaces=ns);nodes[-1].text=(nodes[-1].text or '')+' 本研究项目简称 MP-TOMP，英文全称 Multi-Physics Time-Optimal Motion Planning。'
  if text.startswith('High-speed collaborative robot operations'):
   nodes=p.xpath('.//w:t',namespaces=ns);nodes[-1].text=(nodes[-1].text or '')+' The research project is referred to as MP-TOMP (Multi-Physics Time-Optimal Motion Planning).'
 # The formal English title remains explicitly a candidate, independently of project expansion.
 for t in root.xpath('//w:t',namespaces=ns):
  if t.text=='Time-Optimal Motion Planning under Multiphysical Constraints for High-Performance Collaborative Robots':t.text='Methods for Time-Optimal Motion Planning of Collaborative Robots under Multiphysical Constraints'
 assert count==4,count
 with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as out:
  for item in z.infolist():out.writestr(item,E.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True) if item.filename=='word/document.xml' else z.read(item.filename))
print(dst.name,count,'title runs changed; other ZIP parts unchanged')
