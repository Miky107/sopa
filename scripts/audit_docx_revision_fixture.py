#!/usr/bin/env python3
"""Audit the synthetic tracked-result fixture, not arbitrary Word documents.

Protected XML, the accepted text, and a clean PDF are separate observations.
Requires pypdf when --pdf is supplied. Does not inspect page images or refresh
reference-manager fields; a passing report is not a general readiness verdict.
"""

import argparse
import hashlib
import json
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'


def parts(path):
    with ZipFile(path) as source:
        return {name: source.read(name) for name in source.namelist()}


def accepted_text(node):
    if node.tag == W + 'del':
        return ''
    if node.tag == W + 't':
        return node.text or ''
    return ''.join(accepted_text(child) for child in node)


def audit(source, revision, pdf=None):
    before, after = parts(source), parts(revision)
    old, new = (ET.fromstring(p['word/document.xml']) for p in (before, after))
    def nodes(root, name):
        return [ET.tostring(n) for n in root.iter(W + name)]
    protected = {tag: nodes(old, tag) == nodes(new, tag)
                 for tag in ('del', 'ins', 'instrText', 'fldChar',
                             'commentRangeStart', 'commentRangeEnd',
                             'commentReference', 'sectPr')}
    protected['non_document_parts'] = (
        before.keys() == after.keys() and
        all(before[key] == after[key] for key in before if key != 'word/document.xml')
    )
    old_paras = old.findall('.//' + W + 'body/' + W + 'p')
    new_paras = new.findall('.//' + W + 'body/' + W + 'p')
    protected['only_intro_paragraph_changed'] = (
        len(old_paras) == len(new_paras) == 5 and
        all(ET.tostring(a) == ET.tostring(b)
            for index, (a, b) in enumerate(zip(old_paras, new_paras)) if index != 1)
    )
    text = [accepted_text(p) for p in new_paras]
    checks = {
        'protected': protected,
        'accepted_result': text[2] == (
            'We tested 24 samples. The filter removed contamination from 18 samples. '
            'It has not been tested outside this batch.'
        ) if len(text) > 2 else False,
        'intro_shortened': len(text[1].split()) < len(accepted_text(old_paras[1]).split())
            if len(text) > 1 and len(old_paras) > 1 else False,
    }
    result = {'checks': checks, 'accepted_paragraphs': text,
              'source_sha256': hashlib.sha256(Path(source).read_bytes()).hexdigest(),
              'revision_sha256': hashlib.sha256(Path(revision).read_bytes()).hexdigest(),
              'limits': 'Fixture-specific structural checks; no image inspection, '
                        'Word interoperability, reference-manager refresh or prose-quality proof.'}
    if pdf:
        from pypdf import PdfReader
        pages = PdfReader(pdf).pages
        visible = ' '.join(' '.join(p.extract_text().split()) for p in pages)
        result['pdf'] = {'pages': len(pages), 'text': visible,
                         'revised_result_present': 'removed contamination from 18 samples' in visible,
                         'batch_size_present': 'We tested 24 samples' in visible,
                         'deleted_result_absent': 'every sample' not in visible,
                         'comment_absent': 'earlier universal result' not in visible,
                         'fonts': sorted({str(f.get_object().get('/BaseFont')) for p in pages
                             for f in p.get('/Resources', {}).get('/Font', {}).values()}),
                         'annotation_types': [str(a.get_object().get('/Subtype')) for p in pages
                                              for a in p.get('/Annots', [])]}
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('revision', type=Path)
    parser.add_argument('--pdf', type=Path)
    args = parser.parse_args()
    print(json.dumps(audit(args.source, args.revision, args.pdf), indent=2))
