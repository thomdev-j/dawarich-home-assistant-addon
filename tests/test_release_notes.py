import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ReleaseNotesTest(unittest.TestCase):
    def test_sensitive_pages_document_direct_access_outside_ingress(self):
        documents = {
            'changelog': ROOT / 'dawarich/CHANGELOG.md',
            'docs': ROOT / 'dawarich/DOCS.md',
        }
        required_fragments = (
            'API-key',
            'invitation',
            "frame-ancestors 'none'",
            'ingress',
            'port 3000',
            'external Dawarich URL',
        )

        for name, path in documents.items():
            with self.subTest(document=name):
                text = path.read_text()
                for fragment in required_fragments:
                    self.assertTrue(
                        fragment in text,
                        f'{name} must explain direct access for sensitive pages: missing {fragment!r}',
                    )


if __name__ == '__main__':
    unittest.main()
