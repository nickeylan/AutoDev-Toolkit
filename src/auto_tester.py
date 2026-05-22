import unittest
from typing import Optional

def calculate_offset(base: int, offset: Optional[int] = 0) -> int:
    """
    Calculate numeric offset with null value tolerance
    """
    return base + (offset or 0)

def string_sanitize(raw_str: str) -> str:
    """
    Sanitize input string, remove extra spaces
    """
    return raw_str.strip()

class DevToolAutoTest(unittest.TestCase):
    """
    Standard automated test suite for core toolkit functions
    """
    def test_calculate_offset_normal(self):
        self.assertEqual(calculate_offset(10, 5), 15)

    def test_calculate_offset_null(self):
        self.assertEqual(calculate_offset(10), 10)

    def test_calculate_offset_negative(self):
        self.assertEqual(calculate_offset(10, -3), 7)

    def test_string_sanitize_normal(self):
        self.assertEqual(string_sanitize("  AutoDev Tool  "), "AutoDev Tool")

    def test_string_sanitize_empty(self):
        self.assertEqual(string_sanitize(""), "")

def run_full_test_suite() -> None:
    """
    Execute all registered test cases
    """
    test_loader = unittest.TestLoader()
    test_suite = test_loader.loadTestsFromTestCase(DevToolAutoTest)
    unittest.TextTestRunner(verbosity=2).run(test_suite)

if __name__ == "__main__":
    run_full_test_suite()