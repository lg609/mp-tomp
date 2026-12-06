from common import *
import argparse, math, xml.etree.ElementTree as ET
import pymupdf as pdf
from PIL import Image,ImageChops

def visible(im):
    im=im.convert('RGB')
    if not ImageChops.difference(im,Image.new('RGB',im.size,'white')).getbbox():
        raise ValueError('Blank rendering')

def check(row):
    width=float(row['recommended_width_cm'])
    dpi=int(row.get('dpi') or 600)
    svg=Path(row['svg_path'])
    tree=ET.parse(svg).getroot()
    counts={k:len(tree.findall('.//{*}'+k)) for k in ('path','text','image')}
    with pdf.open(row['pdf_path']) as doc:
        if len(doc)!=1: raise ValueError('Expected one PDF page')
        page=doc[0]
        if abs(page.rect.width-width*72/2.54)>.05: raise ValueError('PDF width mismatch')
        pix=page.get_pixmap()
        visible(Image.frombytes('RGB',(pix.width,pix.height),pix.samples))
        counts.update(pdf_paths=len(page.get_drawings()),pdf_images=len(page.get_image_info()),fonts=[f[3] for f in page.get_fonts()])
        if any(c in page.get_text() for c in ('\ufffd','\u00a4')):
            raise ValueError('Possible missing glyph in PDF. Inspect font coverage.')
        counts['unembedded_fonts']=[f[3] for f in page.get_fonts() if not f[0] or not doc.extract_font(f[0])[3]]
    with pdf.open(svg) as doc:
        pix=doc[0].get_pixmap()
        visible(Image.frombytes('RGB',(pix.width,pix.height),pix.samples))
    with Image.open(row['png_path']) as im:
        im.load()
        if im.width<math.ceil(width*dpi/2.54) or any(abs(d-dpi)>1 for d in im.info.get('dpi',(0,0))):
            raise ValueError('PNG pixels or DPI below target')
        counts['pixels']=im.size
        im.thumbnail((900,900))
        visible(im)
    if not (counts['path'] or counts['text']) or not (counts['pdf_paths'] or counts['fonts']):
        counts['warning']='No vector evidence. Check original raster resolution.'
    if row.get('sha256') and digest(row['source_file'])!=row['sha256']: raise ValueError('Source changed')
    return counts

if __name__=='__main__':
    p=argparse.ArgumentParser(description='Reopen and render indexed outputs. Still inspect them visually.')
    p.add_argument('ids',nargs='*')
    a=p.parse_args()
    root()
    rows=[r for r in table()[1] if not a.ids or r['figure_id'] in a.ids]
    if not rows or set(a.ids)-{r['figure_id'] for r in rows}: p.error('No rows or unknown id')
    failed=0
    for r in rows:
        try:
            if r['status']=='待导出': raise ValueError('Stale or pending output')
            print(r['figure_id'],check(r))
        except Exception as e:
            failed+=1
            print(r['figure_id'],'FAIL',e)
    raise SystemExit(int(bool(failed)))

