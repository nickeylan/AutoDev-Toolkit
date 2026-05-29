import unittest
import time
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO, format="[Tester] %(message)s")

def calculate_offset(base: int, offset: Optional[int] = None) -> int:
    if not isinstance(base, int):
        return 0
    return base + (offset if isinstance(offset, int) else 0)

def string_sanitize(raw_str: str) -> str:
    return raw_str.strip() if isinstance(raw_str, str) else ""

class DevToolAutoTest(unittest.TestCase):
    def test_offset_normal(self):
        self.assertEqual(calculate_offset(10,5),15)
    def test_offset_none(self):
        self.assertEqual(calculate_offset(10,None),10)
    def test_offset_invalid(self):
        self.assertEqual(calculate_offset("abc",5),0)
    def test_offset_negative(self):
        self.assertEqual(calculate_offset(10,-3),7)
    def test_string_sanitize(self):
        self.assertEqual(string_sanitize("  Test  "),"Test")
    def test_string_empty(self):
        self.assertEqual(string_sanitize(""),"")
    def test_string_blank(self):
        self.assertEqual(string_sanitize("    "),"")

def run_full_test_suite():
    start = time.time()
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(DevToolAutoTest)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    duration = round(time.time() - start, 3)
    coverage = round((result.testsRun - len(result.failures)) / result.testsRun * 100, 2) if result.testsRun > 0 else 0
    logging.info(f"Test suite finished: run={result.testsRun}, fail={len(result.failures)}, time={duration}s, coverage={coverage}%")

if __name__ == "__main__":
    run_full_test_suite()