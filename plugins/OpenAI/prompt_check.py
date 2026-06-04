import logging
import re
from typing import Dict, Any

logging.basicConfig(level=logging.INFO, format="[OpenAIPromptChecker] %(message)s")

MAX_PROMPT_LENGTH = 128000  # GPT-4o default context window
PLACEHOLDER_PATTERN = re.compile(r"\{[a-zA-Z0-9_]+\}")

def check_prompt_spec(prompt: str) -> Dict[str, Any]:
    """
    Check OpenAI prompt for common issues
    Args:
        prompt: Prompt text to check
    Returns:
        Dictionary with check results
    """
    issues = []
    warnings = []

    if not isinstance(prompt, str) or prompt.strip() == "":
        issues.append("EMPTY_PROMPT")
        return {"issues": issues, "warnings": warnings, "pass": False, "length": 0}

    prompt_length = len(prompt)
    
    if prompt_length > MAX_PROMPT_LENGTH:
        issues.append(f"PROMPT_TOO_LONG: {prompt_length} > {MAX_PROMPT_LENGTH}")
    
    if prompt_length < 10:
        warnings.append("VERY_SHORT_PROMPT")
    
    if re.search(r"[ \t]{2,}", prompt):
        warnings.append("MULTIPLE_WHITESPACES")
    
    if re.search(r"\n{3,}", prompt):
        warnings.append("EXCESSIVE_NEWLINES")
    
    placeholders = PLACEHOLDER_PATTERN.findall(prompt)
    if len(placeholders) > 10:
        warnings.append(f"TOO_MANY_PLACEHOLDERS: {len(placeholders)}")

    result = {
        "issues": issues,
        "warnings": warnings,
        "pass": len(issues) == 0,
        "length": prompt_length,
        "placeholders": placeholders
    }

    logging.info(f"Prompt check completed: issues={len(issues)}, warnings={len(warnings)}")
    return result