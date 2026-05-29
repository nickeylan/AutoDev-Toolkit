import re
import logging
from typing import List, Dict

logging.basicConfig(level=logging.INFO, format="[Linter] %(message)s")
PATTERN_CHARS = re.compile(r"[\u4e00-\u9fa5]")
TRAILING_SPACE = re.compile(r"[ \t]+$")

def lint_code_style(code_text: str) -> Dict[str, Any]:
    errors: List[str] = []
    warnings: List[str] = []

    if not isinstance(code_text, str):
        return {"errors":[],"warnings":[],"pass":False}

    if PATTERN_CHARS.search(code_text):
        errors.append("NON_LATIN_CHARACTERS")

    lines = code_text.splitlines()
    for idx, line in enumerate(lines):
        stripped = line.rstrip()
        if len(stripped) > 120:
            warnings.append(f"LINE_{idx+1}_TOO_LONG")
        if TRAILING_SPACE.search(line):
            warnings.append(f"LINE_{idx+1}_TRAILING_SPACE")

    result = {"errors":errors,"warnings":warnings,"pass":len(errors)==0}
    logging.info(f"Lint completed: errors={len(errors)}, warnings={len(warnings)}")
    return result

if __name__ == "__main__":
    lint_code_style("def test():\n    return 1+1")