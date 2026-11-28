import unittest
import json
from cli import validate_json, get_stats

class TestJsonLens(unittest.TestCase):
    def test_valid_json_object(self):
        content = '{"name": "test", "value": 123}'
        valid, msg, data = validate_json(content)
        self.assertTrue(valid)
        stats = get_stats(data)
        self.assertEqual(stats["type"], "object")
        self.assertEqual(stats["keys_count"], 2)

    def test_valid_json_array(self):
        content = '[1, 2, 3]'
        valid, msg, data = validate_json(content)
        self.assertTrue(valid)
        stats = get_stats(data)
        self.assertEqual(stats["type"], "array")
        self.assertEqual(stats["items_count"], 3)

    def test_invalid_json(self):
        content = '{"name": "test", invalid}'
        valid, msg, data = validate_json(content)
        self.assertFalse(valid)
        self.assertIn("JSONDecodeError", msg)

if __name__ == "__main__":
    unittest.main()
