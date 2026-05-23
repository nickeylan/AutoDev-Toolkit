import re
from typing import List, Dict

PATTERN_INVALID_CHARS = re.compile(r"[\u4e00-\u9fa5]")

def lint_code_style(code_text: str) -> Dict[str, Any]:
    errors: List[str] = []
    warnings: List[str] = []

    if not isinstance(code_text, str):
        return {"errors": [], "warnings": [], "pass": False}

    if PATTERN_INVALID_CHARS.search(code_text):
        errors.append("NON_LATIN_CHARACTERS")

    lines = code_text.splitlines()
    for idx, line in enumerate(lines):
        stripped = line.rstrip()
        if len(stripped) > 120:
            warnings.append(f"LINE_{idx+1}_TOO_LONG")

    return {
        "errors": errors,
        "warnings": warnings,
        "pass": len(errors) == 0
    }

if __name__ == "__main__":
    print(lint_code_style("def test():\n    return 1+1"))