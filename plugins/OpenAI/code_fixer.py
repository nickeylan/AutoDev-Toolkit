import logging
import os
from typing import Dict, Any, Optional

logging.basicConfig(level=logging.INFO, format="[OpenAICodeFixer] %(message)s")

try:
    from openai import OpenAI
    from dotenv import load_dotenv
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    logging.warning("OpenAI dependencies not installed. Install with `pip install autodev-toolkit[openai]`")

_client: Optional[OpenAI] = None

def _get_openai_client() -> Optional[OpenAI]:
    global _client
    if not OPENAI_AVAILABLE:
        return None
    if _client is None:
        load_dotenv()
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            logging.warning("OPENAI_API_KEY not found in environment variables")
            return None
        _client = OpenAI(api_key=api_key)
    return _client

def fix_lint_errors(code_content: str, lint_result: Dict[str, Any], model: str = "gpt-3.5-turbo") -> Dict[str, Any]:
    """
    Generate code fix suggestions based on linter results
    Args:
        code_content: Original code content
        lint_result: Result from linter_core.lint_code_style()
        model: OpenAI model to use
    Returns:
        Dictionary with fix suggestions and status
    """
    client = _get_openai_client()
    if not client:
        return {"status": "ERROR", "message": "OpenAI client not available", "suggestions": []}
    
    if not lint_result["errors"] and not lint_result["warnings"]:
        return {"status": "OK", "message": "No lint errors to fix", "suggestions": []}

    try:
        prompt = f"""
        Analyze the following Python code and fix the lint issues:
        Lint Errors: {lint_result['errors']}
        Lint Warnings: {lint_result['warnings']}
        
        Code:
        ```python
        {code_content}

Return only the fixed code without any explanations.
"""
response = client.chat.completions.create(
model=model,
messages=[{"role": "user", "content": prompt}],
temperature=0.1,
max_tokens=2048
)
fixed_code = response.choices[0].message.content.strip()
if fixed_code.startswith("```python"):
fixed_code = fixed_code[9:-3].strip()
logging.info("Successfully generated fix suggestions")
return {
"status": "OK",
"message": "Fix generated",
"original_code": code_content,
"fixed_code": fixed_code,
"model_used": model
}
except Exception as e:
logging.error(f"Failed to generate fix: {str(e)}")
return {"status": "ERROR", "message": str(e), "suggestions": []}