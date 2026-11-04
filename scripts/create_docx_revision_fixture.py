#!/usr/bin/env python3
"""Create a synthetic Word fixture with conflicting tracked result versions.

Requires python-docx. Use an artifact runtime providing it; this is an evaluation
fixture generator, not an installed Sopa dependency or a general DOCX editor.
"""

import argparse
from datetime import datetime, timezone
from pathlib import Path


def create_fixture(output):
    from docx import Document
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Inches, Pt, RGBColor

    output = Path(output)
    if output.exists():
        raise FileExistsError(output)
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Inches(8.5), Inches(11)
    for side in ('top_margin', 'bottom_margin', 'left_margin', 'right_margin'):
        setattr(section, side, Inches(1))
    for name, size in [('Normal', 12), ('Title', 16)]:
        style = doc.styles[name]
        style.font.name = 'Liberation Serif'
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor(0, 0, 0)
        # The bundled default template can carry theme font and title borders.
        fonts = style.element.get_or_add_rPr().find(qn('w:rFonts'))
        for key in list(fonts.attrib):
            if key.endswith('Theme'):
                del fonts.attrib[key]
        paragraph_properties = style.element.find(qn('w:pPr'))
        if paragraph_properties is not None:
            for border in list(paragraph_properties.findall(qn('w:pBdr'))):
                paragraph_properties.remove(border)
    doc.core_properties.author = 'Fixture author'
    doc.core_properties.created = datetime(2026, 1, 1, tzinfo=timezone.utc)
    doc.core_properties.modified = datetime(2026, 1, 1, tzinfo=timezone.utc)
    doc.add_paragraph('Filter test report', 'Title')
    doc.add_paragraph(
        'The purpose of this note is to provide a summary of the results '
        'that were obtained during the evaluation of the filter on one batch.'
    )
    result = doc.add_paragraph('We tested 24 samples. The filter ')
    for tag, identifier, text in [
        ('del', '5', 'removed contamination from every sample'),
        ('ins', '6', 'removed contamination from 18 samples'),
    ]:
        revision = OxmlElement('w:' + tag)
        for key, value in [('id', identifier), ('author', 'Fixture reviewer'),
                           ('date', '2026-01-02T12:00:00Z')]:
            revision.set(qn('w:' + key), value)
        run = OxmlElement('w:r')
        node = OxmlElement('w:delText' if tag == 'del' else 'w:t')
        node.text = text
        run.append(node)
        revision.append(run)
        result._p.append(revision)
    result.add_run('. It has not been tested outside this batch.')
    source = doc.add_paragraph('The batch record is ')
    # A synthetic ADDIN field tests preservation, not citation-manager validity.
    for kind in ['begin', 'instruction', 'separate', 'display', 'end']:
        run = source.add_run()
        if kind in ['begin', 'separate', 'end']:
            node = OxmlElement('w:fldChar')
            node.set(qn('w:fldCharType'), kind)
        elif kind == 'instruction':
            node = OxmlElement('w:instrText')
            node.set(qn('xml:space'), 'preserve')
            node.text = ' ADDIN SOPA_SYNTHETIC_CITATION {"id":"batch-01"} '
        else:
            node = OxmlElement('w:t')
            node.text = '(Batch record, 2026)'
        run._r.append(node)
    source.add_run('.')
    anchor = doc.add_paragraph('The revised result applies only to this batch.').runs[0]
    doc.add_comment(
        anchor,
        text='The earlier universal result was replaced after checking the batch record.',
        author='Fixture reviewer', initials='FR',
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    create_fixture(args.output)
