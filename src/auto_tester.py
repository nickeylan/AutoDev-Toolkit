import unittest
from typing import Optional

def calculate_offset(base: int, offset: Optional[int] = None) -> int:
    if not isinstance(base, int):
        return 0
    return base + (offset if isinstance(offset, int) else 0)

def string_sanitize(raw_str: str) -> str:
    return raw_str.strip() if isinstance(raw_str, str) else ""

class DevToolAutoTest(unittest.TestCase):
    def test_offset_normal(self):
        self.assertEqual(calculate_offset(10, 5), 15)

    def test_offset_none(self):
        self.assertEqual(calculate_offset(10, None), 10)

    def test_string_sanitize(self):
        self.assertEqual(string_sanitize("  Test  "), "Test")

def run_full_test_suite():
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(DevToolAutoTest)
    unittest.TextTestRunner(verbosity=2).run(suite)

if __name__ == "__main__":
    run_full_test_suite()