#!/usr/bin/env python3
"""
OpenAI Plugin Usage Demo
Run with: python examples/openai_usage_demo.py
Requires: pip install autodev-toolkit[openai]
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.linter_core import lint_code_style
from plugins.openai import fix_lint_errors, check_prompt_spec, clean_openai_project

def demo_prompt_check():
    print("\n=== OpenAI Prompt Check Demo ===")
    test_prompt = """
    Write a Python function to calculate factorial.
    
    Input: {number}
    Output: Factorial of the input number
    """
    result = check_prompt_spec(test_prompt)
    print(f"Prompt length: {result['length']}")
    print(f"Placeholders found: {result['placeholders']}")
    print(f"Check passed: {result['pass']}")
    print(f"Issues: {result['issues']}")
    print(f"Warnings: {result['warnings']}")

def demo_lint_fix():
    print("\n=== Lint Error Auto-Fix Demo ===")
    test_code = """
def calculate_sum(a,b):
    return a + b

def print_hello():
    print("Hello World")
    """
    lint_result = lint_code_style(test_code)
    print(f"Original lint result: errors={lint_result['errors']}, warnings={lint_result['warnings']}")
    
    fix_result = fix_lint_errors(test_code, lint_result)
    if fix_result["status"] == "OK":
        print("\nFixed code:")
        print(fix_result["fixed_code"])
    else:
        print(f"Fix failed: {fix_result['message']}")

def demo_cleanup():
    print("\n=== OpenAI Project Cleanup Demo ===")
    stats = clean_openai_project(".")
    print(f"Cleanup stats: {stats}")

if __name__ == "__main__":
    print("AutoDev-Toolkit v1.0.6 OpenAI Plugin Demo")
    demo_prompt_check()
    demo_lint_fix()
    demo_cleanup()
    print("\nAll demos completed successfully")