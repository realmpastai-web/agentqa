import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from detect import describe_change  # noqa: E402


class ChangesFeedTests(unittest.TestCase):
    def test_hash_change_without_price_change_is_not_published(self):
        self.assertIsNone(describe_change({'hash': 'old', 'prices': ['$49 / mo']}, ['$49 / mo']))

    def test_price_change_is_published(self):
        self.assertEqual(
            describe_change({'hash': 'old', 'prices': ['$49 / mo']}, ['$59 / mo']),
            'pricing figures changed: $59 / mo',
        )

    def test_first_sighting_is_not_a_change(self):
        self.assertIsNone(describe_change(None, ['$49 / mo']))

    def test_changes_json_has_no_content_only_entries(self):
        changes = json.loads((ROOT / 'data/changes.json').read_text())
        noise = [c for c in changes if c['what'] == 'page content changed']
        self.assertEqual(len(noise), 0)


if __name__ == '__main__':
    unittest.main()
