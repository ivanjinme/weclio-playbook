"""Run from the repository root: python -B -m unittest discover -s skills/docx/tests -v."""
import importlib.util
from pathlib import Path, PureWindowsPath
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

SKILL_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL_DIR / 'scripts'))
sys.path.insert(0, str(SKILL_DIR / 'scripts/office'))
import accept_changes


class AcceptChangesTests(unittest.TestCase):
    def test_timeout_reports_failure_and_preserves_input(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / 'input.docx'
            output = Path(temp) / 'output.docx'
            source.write_bytes(b'original with tracked changes')
            with patch.object(accept_changes, '_setup_libreoffice_macro', return_value=True), \
                    patch.object(accept_changes, 'get_soffice_env', return_value={}), \
                    patch.object(accept_changes.subprocess, 'run',
                                 side_effect=subprocess.TimeoutExpired('soffice', 30)):
                _, message = accept_changes.accept_changes(str(source), str(output))
            self.assertTrue(message.startswith('Error:'), message)
            self.assertNotIn('Successfully', message)
            self.assertEqual(source.read_bytes(), b'original with tracked changes')


@unittest.skipUnless(importlib.util.find_spec('defusedxml'), 'defusedxml required for comments')
class CommentTests(unittest.TestCase):
    def test_existing_comments_receive_required_namespace_declarations(self):
        import comment

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / 'word').mkdir()
            comments = root / 'word/comments.xml'
            comments.write_text(
                '<w:comments xmlns:w="' + comment.NS['w'] + '">'
                '<w:comment w:id="0" w:author="Alice"><w:p><w:r><w:t>Existing</w:t>'
                '</w:r></w:p></w:comment></w:comments>', encoding='utf-8')
            comment.add_comment(root, 'New & existing')
            document = ET.parse(comments)
            self.assertEqual([t.text for t in document.iter('{' + comment.NS['w'] + '}t')],
                             ['Existing', 'New & existing'])
            self.assertIsNotNone(document.find('.//{' + comment.NS['w'] + '}p[@{'
                                               + comment.NS['w14'] + '}paraId]'))


@unittest.skipUnless(importlib.util.find_spec('lxml') and importlib.util.find_spec('defusedxml'),
                     'lxml and defusedxml required for XSD validation')
class WordSchemaTests(unittest.TestCase):
    def test_chart_and_theme_schemas_use_portable_paths(self):
        from validators.base import BaseSchemaValidator

        with tempfile.TemporaryDirectory() as temp:
            validator = BaseSchemaValidator(temp)
            for path_type in (Path, PureWindowsPath):
                for part, mapping in [('word/charts/chart1.xml', 'chart'),
                                      ('word/theme/theme1.xml', 'theme')]:
                    with self.subTest(path_type=path_type.__name__, part=part):
                        self.assertEqual(validator._get_schema_path(path_type(part)),
                                         validator.schemas_dir / validator.SCHEMA_MAPPINGS[mapping])

    def test_comment_markers_require_comment_definitions(self):
        from validators.docx import DOCXSchemaValidator

        with tempfile.TemporaryDirectory() as temp:
            word = Path(temp) / 'word'
            word.mkdir()
            for markers in ('<w:r><w:commentReference w:id="77"/></w:r>',
                            '<w:commentRangeStart w:id="77"/>'
                            '<w:commentRangeEnd w:id="77"/>', ''):
                with self.subTest(markers=markers):
                    (word / 'document.xml').write_text(
                        '<w:document xmlns:w="' + DOCXSchemaValidator.WORD_2006_NAMESPACE + '">'
                        '<w:body><w:p>' + markers + '</w:p></w:body></w:document>',
                        encoding='utf-8')
                    validator = DOCXSchemaValidator(temp)
                    self.assertEqual(validator.validate_comment_markers(), not bool(markers))

    def test_auto_repair_help_does_not_promise_para_id_repair(self):
        result = subprocess.run(
            [sys.executable, '-B', str(SKILL_DIR / 'scripts/office/validate.py'), '--help'],
            capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        help_text = ' '.join(result.stdout.split())
        self.assertIn('durableId', help_text)
        self.assertIn('paraId is checked but not auto-repaired', help_text)


if __name__ == '__main__':
    unittest.main()
