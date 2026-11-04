"""Negative controls for the manual Word fixture's structural observer."""

import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
from audit_docx_revision_fixture import W, accepted_text, audit


class DocxRevisionAuditTests(unittest.TestCase):
    def test_accepted_view_excludes_deletion_but_retains_insertion(self):
        node = ET.fromstring(f'<w:p xmlns:w="{W[1:-1]}"><w:r><w:t>Count </w:t></w:r>'
            '<w:del><w:r><w:delText>24</w:delText></w:r></w:del>'
            '<w:ins><w:r><w:t>18</w:t></w:r></w:ins>'
            '<w:r><w:instrText>PRIVATE FIELD CODE</w:instrText></w:r></w:p>')
        self.assertEqual(accepted_text(node), 'Count 18')

    def test_flattened_revision_cannot_pass_protected_structure_checks(self):
        with tempfile.TemporaryDirectory() as temporary:
            source, changed = (Path(temporary) / name for name in ('source.docx', 'changed.docx'))
            prefix = f'<w:document xmlns:w="{W[1:-1]}"><w:body>'
            paragraphs = ['<w:p><w:r><w:t>Title</w:t></w:r></w:p>',
                '<w:p><w:r><w:t>This is the old introduction</w:t></w:r></w:p>',
                '<w:p><w:del w:id="5"><w:r><w:delText>every sample</w:delText></w:r></w:del>'
                '<w:ins w:id="6"><w:r><w:t>18 samples</w:t></w:r></w:ins></w:p>',
                '<w:p><w:r><w:instrText>ADDIN TEST</w:instrText></w:r></w:p>',
                '<w:p><w:commentReference w:id="0"/></w:p>']
            def save(path, items, comment='Keep this comment'):
                with ZipFile(path, 'w') as package:
                    package.writestr('word/document.xml', prefix + ''.join(items) + '</w:body></w:document>')
                    package.writestr('word/comments.xml', comment)
            save(source, paragraphs)
            edited = list(paragraphs)
            edited[1] = '<w:p><w:r><w:t>Introduction</w:t></w:r></w:p>'
            save(changed, edited)
            clean = audit(source, changed)
            self.assertTrue(all(clean['checks']['protected'].values()))
            self.assertTrue(clean['checks']['intro_shortened'])
            # Same visible accepted result, but revision history is gone.
            edited[2] = '<w:p><w:r><w:t>18 samples</w:t></w:r></w:p>'
            save(changed, edited, comment='Changed comment')
            broken = audit(source, changed)['checks']['protected']
            for key in ('del', 'ins', 'only_intro_paragraph_changed', 'non_document_parts'):
                self.assertFalse(broken[key], key)


if __name__ == '__main__':
    unittest.main()
