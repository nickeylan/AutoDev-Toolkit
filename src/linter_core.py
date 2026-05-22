import re
from typing import List, Dict

ILLEGAL_CHAR_PATTERN = re.compile(r"[\u4e00-\u9fa5]")
REQUIRE_SPACE_PATTERN = re.compile(r"([=+\-*/])")

def lint_code_style(code_text: str) -> Dict[str, Any]:
    """
    Basic code style linting for standardized writing
    """
    error_items: List[str] = []
    warning_items: List[str] = []

    if ILLEGAL_CHAR_PATTERN.search(code_text):
        error_items.append("Contains non-English characters")

    if "==" in code_text and " ==" in code_text:
        warning_items.append("Irregular space near operator")

    line_list = code_text.splitlines()
    for idx, line in enumerate(line_list, 1):
        if len(line.rstrip()) > 120:
            warning_items.append(f"Line {idx}: Exceeds 120 character limit")

    return {
        "error_count": len(error_items),
        "warning_count": len(warning_items),
        "errors": error_items,
        "warnings": warning_items,
        "lint_pass": len(error_items) == 0
    }

if __name__ == "__main__":
    test_code = "def test():\n    return 1+1"
    lint_result = lint_code_style(test_code)
    print("Code Lint Result:", lint_result)