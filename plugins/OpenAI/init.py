"""
OpenAI Ecosystem Plugin for AutoDev-Toolkit
Optional dependency: install with `pip install autodev-toolkit[openai]`
"""
from .code_fixer import fix_lint_errors
from .prompt_check import check_prompt_spec
from .env_scan import clean_openai_project

__all__ = ["fix_lint_errors", "check_prompt_spec", "clean_openai_project"]