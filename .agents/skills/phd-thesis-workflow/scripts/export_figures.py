from common import *
from validate_figures import check
import argparse, json, math, shutil, subprocess, traceback, uuid
import pymupdf as pdf
from PIL import Image

def ppt_page(src,n,tmp,hidden,backend):
    from pptx import Presentation
    deck=Presentation(src)
    if n>len(deck.slides): raise IndexError('Slide out of range')
    slide=deck.slides[n-1]
    if slide._element.get('show','1') in ('0','false','off') and not hidden: return None
    out=tmp/'page.pdf'
    if backend=='auto':
        backend='office' if os.name=='nt' else 'libreoffice'
        if backend=='office':
            import winreg
            try: winreg.OpenKey(winreg.HKEY_CLASSES_ROOT,'PowerPoint.Application').Close()
            except OSError: backend='libreoffice'
    if backend=='office':
        import win32com.client
        copy=tmp/'input.pptx'
        shutil.copyfile(src,copy)
        app=win32com.client.Dispatch('PowerPoint.Application')
        pres=app.Presentations.Open(str(copy),False,False,False)
        try:
            for i in range(1,pres.Slides.Count+1):
                pres.Slides(i).SlideShowTransition.Hidden=0 if i==n else -1
            pres.SaveAs(str(out),32)
        finally:
            pres.Saved=True
            pres.Close()
    else:
        exe=shutil.which('soffice') or shutil.which('libreoffice')
        if not exe:
            candidate=Path(os.getenv('ProgramFiles',''))/'LibreOffice/program/soffice.exe'
            if not candidate.exists(): raise RuntimeError('Need desktop PowerPoint + pywin32, LibreOffice on PATH, or pre-exported PDF')
            exe=str(candidate)
        for i,s in enumerate(deck.slides,1): s._element.set('show','1' if i==n else '0')
        deck.save(tmp/'page.pptx')
        subprocess.run([exe,'-env:UserInstallation='+(tmp/'profile').as_uri(),'--headless','--convert-to','pdf:impress_pdf_Export:{"ExportHiddenSlides":{"type":"boolean","value":"false"}}','--outdir',str(tmp),str(tmp/'page.pptx')],check=True,timeout=180)
    doc=pdf.open(out)
    if len(doc)!=1: raise ValueError('Renderer did not isolate one slide. Export selected page to PDF manually.')
    return doc

def bounds(page,crop,pad,trim):
    box=page.rect
    if crop:
        l,t,r,b=map(float,crop.split(','))
        if not (0<=l<r<=1 and 0<=t<b<=1): raise ValueError('Invalid normalized crop')
        box=pdf.Rect(l*box.width,t*box.height,r*box.width,b*box.height)
    if not trim: return box
    z=min(3,2400/max(box.width,box.height))
    pix=page.get_pixmap(matrix=pdf.Matrix(z,z),clip=box,colorspace=pdf.csGRAY)
    bb=Image.frombytes('L',(pix.width,pix.height),pix.samples).point(lambda x:255 if x<249 else 0).getbbox()
    if not bb: raise ValueError('Empty crop')
    l,t,r,b=bb
    return box & pdf.Rect((l+pix.x)/z-pad,(t+pix.y)/z-pad,(r+pix.x)/z+pad,(b+pix.y)/z+pad)

def export(row,args,style):
    key=check_id(row['figure_id'])
    src=Path(row['source_file']).resolve()
    n=int(row.get('source_slide') or 1)
    if n<1 or not row.get('evidence_type'): raise ValueError('Require positive page and evidence_type')
    width=float(args.width or row.get('recommended_width_cm') or style['width_cm'])
    dpi=int(args.dpi or row.get('dpi') or style['dpi'])
    if not 0<width<=100 or not 1<=dpi<=2400: raise ValueError('Invalid output size')
    mode=args.svg or row.get('svg_mode') or 'path'
    if mode not in ('path','text'): raise ValueError('Invalid SVG mode')
    stamp=datetime.datetime.now().strftime('v%Y%m%d_%H%M%S_')+uuid.uuid4().hex[:6]
    prev=dict(row)
    row.update(version=stamp,updated_at=now(),recommended_width_cm=str(width),dpi=str(dpi),svg_mode=mode,status='待验证',sha256=digest(src),source_slide=str(n))
    with tempfile.TemporaryDirectory(dir=Path('figures').resolve()) as d:
        tmp=Path(d)
        if src.suffix.lower()=='.pptx':
            doc=ppt_page(src,n,tmp,args.include_hidden,args.backend)
            if doc is None: return dict(skipped='hidden',page=n)
            i=0
        elif src.suffix.lower()=='.pdf':
            doc=pdf.open(src)
            i=n-1
        else: raise ValueError('Expected PPTX or PDF. Render other editable sources to PDF first.')
        with doc, pdf.open() as output:
            page=doc[i]
            if page.rotation: page.remove_rotation()
            clip=bounds(page,row.get('crop'),style['padding_pt'],not args.no_trim)
            w=width*72/2.54
            target=output.new_page(width=w,height=w*clip.height/clip.width)
            target.show_pdf_page(target.rect,doc,i,clip=clip)
            paths={}
            for field,folder,ext in [('pdf_path','pdf','pdf'),('svg_path','svg','svg'),('png_path',f'png_{dpi}dpi','png'),('preview_path','previews','png')]:
                f=Path('figures')/folder/stamp/(key+'.'+ext)
                f.parent.mkdir(parents=True,exist_ok=True)
                paths[field]=f
                row[field]=f.as_posix()
            output.save(paths['pdf_path'],garbage=4,deflate=True)
            paths['svg_path'].write_text(target.get_svg_image(text_as_path=mode=='path'),encoding='utf-8')
            z=math.ceil(width*dpi/2.54)/target.rect.width
            pix=target.get_pixmap(matrix=pdf.Matrix(z,z))
            pix.set_dpi(dpi,dpi)
            pix.save(paths['png_path'])
            target.get_pixmap(matrix=pdf.Matrix(2,2)).save(paths['preview_path'])
            scale=w/clip.width
            sizes=sorted({round(s['size']*scale,2) for b in page.get_text('dict',clip=clip,flags=0)['blocks'] for line in b.get('lines',[]) for s in line['spans']})
            rect=list(clip)
    report=check(row)
    if src.suffix.lower()=='.pptx':
        from pptx import Presentation
        from matplotlib.font_manager import fontManager
        declared=sorted({e.get('typeface') for e in Presentation(src).slides[n-1]._element.iter()
                         if e.get('typeface') and not e.get('typeface').startswith('+')})
        local={f.name.casefold() for f in fontManager.ttflist}
        report['explicit_slide_fonts']=declared
        report['check_missing_or_alias']=[f for f in declared if f.casefold() not in local]
        # Theme fonts and Office substitutions still require manual comparison.
    report.update(clip_pt=rect,final_text_pt=sizes,previous=prev,current=row,trim=not args.no_trim,backend=args.backend)
    put(INDEX,'figure_id',row)
    return report

def main():
    p=argparse.ArgumentParser(description='Export selected figure IDs from the project CSV. One-based PPTX/PDF pages.')
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--ids',nargs='+')
    g.add_argument('--all',action='store_true')
    p.add_argument('--include-hidden',action='store_true')
    p.add_argument('--no-trim',action='store_true')
    p.add_argument('--backend',choices=['auto','office','libreoffice'],default='auto')
    p.add_argument('--svg',choices=['path','text'])
    p.add_argument('--width',type=float)
    p.add_argument('--dpi',type=int)
    a=p.parse_args()
    root()
    rows=table()[1]
    ids=[r['figure_id'] for r in rows]
    if len(set(ids))!=len(ids) or not rows or set(a.ids or [])-set(ids): p.error('Empty, duplicate or unknown IDs')
    style=config('config/figure_style.yaml')
    failures=0
    for row in rows:
        key=row['figure_id']
        if not a.all and key not in a.ids: continue
        try: result=export(row,a,style)
        except Exception:
            failures+=1
            result=dict(error=traceback.format_exc())
        Path('figures/logs').mkdir(parents=True,exist_ok=True)
        with open('figures/logs/export.jsonl','a',encoding='utf-8') as f:
            f.write(json.dumps(dict(time=now(),id=key,**result),ensure_ascii=False)+'\n')
        print(key,{k:v for k,v in result.items() if k not in ('previous','current')})
    return int(bool(failures))

if __name__=='__main__': raise SystemExit(main())
