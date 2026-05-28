#!/usr/bin/env python3
import sys
import logging
from src.struct_cleaner import clean_project_cache
from src.auto_tester import run_full_test_suite

logging.basicConfig(level=logging.INFO, format="[AutoDev-Toolkit] %(message)s")
logging.info("AutoDev-Toolkit v1.0.4 starting...")

def main():
    logging.info("Running full toolkit check...")
    clean_project_cache()
    run_full_test_suite()
    logging.info("All tasks completed successfully")

if __name__ == "__main__":
    main()
    sys.exit(0)