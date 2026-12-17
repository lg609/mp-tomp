"""Resolve an indexed paper and extract local PDF evidence for an agent's close reading.

Without --output, print a compact inventory. --output writes a new JSON context including
per-page source text. It never marks a paper as read or writes a completed report.
"""
import argparse
import csv
import hashlib
import json
import re
from pathlib import Path


def inside(root, value):
    path = (root / value).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError('索引路径超出工程目录')
    return path


def resolve(project, identifier, extract=False):
    root = project.resolve()
    library = root / '03-literature'
    key = identifier.strip().upper()
    if key.startswith('HANDOFF-V1.1-'):
        key = key.removeprefix('HANDOFF-V1.1-')
    if not re.fullmatch(r'[A-Z]+\d+', key):
        raise ValueError('请输入稳定文献编号，例如 D05')
    with (library / 'reference_index.csv').open(encoding='utf-8-sig', newline='') as f:
        matches = [r for r in csv.DictReader(f) if (r.get('ref_id') or r['id'].split('-')[-1]).upper() == key]
    if len(matches) != 1:
        raise ValueError(f'{key} 匹配 {len(matches)} 条索引，需先消歧')
    row = matches[0]
    if row.get('priority') == '专利查新' or key == 'V12':
        raise ValueError('该编号为专利线索，应采用专利核验流程')
    context = dict(ref_id=key, record=row, pdf_status='missing', pdf=None, pages=[], resources=[], existing_reports=[])
    candidates = []
    if row.get('pdf_path'):
        path = inside(library, row['pdf_path'])
        if path.is_file():
            candidates.append(path)
    if not candidates:
        candidates = [p for p in (library / 'papers').rglob('*.pdf') if p.name.startswith(key + '_')]
        # An unmanaged local PDF is a candidate until title, version and author are checked.
        context['unindexed_pdf_candidates'] = [str(p) for p in candidates]
        candidates = []
    if candidates:
        path = candidates[0]
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        context.update(pdf=str(path), sha256=digest)
        if not row.get('sha256'):
            context['pdf_status'] = 'hash_unregistered'
        elif digest != row['sha256']:
            context['pdf_status'] = 'hash_mismatch'
        else:
            import pymupdf
            with pymupdf.open(path) as pdf:
                if pdf.needs_pass or not len(pdf):
                    raise ValueError('PDF 加密或无页面')
                context.update(pdf_status='available', page_count=len(pdf))
                if extract:
                    context['pages'] = [dict(pdf_page=n+1, text=page.get_text()) for n, page in enumerate(pdf)]
                    if not any(p['text'].strip() for p in context['pages']):
                        context['pdf_status'] = 'scan_requires_ocr'
    for field in ['package', 'note_path', 'evidence']:
        if row.get(field):
            p = inside(library, row[field])
            context[field] = dict(path=str(p), exists=p.is_file())
    index = library / 'download_reports/resource_index.csv'
    if index.exists():
        with index.open(encoding='utf-8-sig', newline='') as f:
            for item in csv.DictReader(f):
                if item['id'] == key:
                    if item.get('local'):
                        p = inside(library, item['local'])
                        item['local_exists'] = p.is_file()
                        item['local_hash_matches'] = bool(p.is_file() and item.get('sha256') and hashlib.sha256(p.read_bytes()).hexdigest() == item['sha256'])
                    context['resources'].append(item)
    for base in [library/'study_packages', library/'reading_notes', library/'论文精读']:
        if base.exists():
            for p in base.rglob('*'):
                if p.is_file() and p.suffix.lower() in ['.md','.pptx','.json'] and (p.name.startswith(key+'_') or p.parent.name.startswith(key+'-')):
                    context['existing_reports'].append(str(p))
    # Existing presentations remain secondary evidence even when their manifest says "deep reading".
    manifest = library/'论文精读/manifest.json'
    if manifest.exists():
        context['existing_manifest'] = str(manifest)
    return context


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('identifier')
    parser.add_argument('--project', type=Path, default=Path.cwd())
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.output and args.output.exists():
        parser.error('输出文件已存在，请另选版本或路径')
    try:
        result = resolve(args.project, args.identifier, bool(args.output))
    except (ValueError, OSError) as e:
        parser.exit(2, str(e)+'\n')
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open('x',encoding='utf8') as f:
            json.dump(result,f,ensure_ascii=False,indent=2)
    else:
        print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
