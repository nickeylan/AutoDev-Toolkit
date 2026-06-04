import os
import shutil
import stat
import logging
from typing import Dict, List
from src.struct_cleaner import is_safe_path, PROTECTED_PATHS, _remove_readonly

logging.basicConfig(level=logging.INFO, format="[OpenAIEnvCleaner] %(message)s")

OPENAI_CACHE_DIRS: List[str] = [".openai_cache", "openai_cache", ".cache/openai"]
OPENAI_LOG_FILES: List[str] = ["openai.log", "api.log", "requests.log", "openai_api.log"]
OPENAI_TEMP_FILES: List[str] = [".openai_key", ".api_key.tmp", "payload.json.tmp"]

def clean_openai_project(root_path: str = ".") -> Dict[str, int]:
    """
    Clean OpenAI project specific cache and log files
    Args:
        root_path: Project root directory
    Returns:
        Dictionary with cleanup statistics
    """
    stats = {"files_removed": 0, "dirs_removed": 0, "skipped": 0}
    root = os.path.abspath(root_path)

    if not is_safe_path(root):
        logging.warning("Operation aborted: path not in safe list")
        return stats

    if not os.path.isdir(root):
        logging.warning("Target path is not a directory")
        return stats

    for current_dir, dirs, files in os.walk(root):
        if any(pt in current_dir for pt in PROTECTED_PATHS):
            stats["skipped"] += 1
            continue

        for file in files:
            if file in OPENAI_LOG_FILES or file in OPENAI_TEMP_FILES:
                try:
                    fp = os.path.join(current_dir, file)
                    os.remove(fp)
                    stats["files_removed"] += 1
                except Exception:
                    stats["skipped"] += 1

        for dn in dirs:
            if dn in OPENAI_CACHE_DIRS:
                try:
                    dp = os.path.join(current_dir, dn)
                    shutil.rmtree(dp, onerror=_remove_readonly)
                    stats["dirs_removed"] += 1
                except Exception:
                    stats["skipped"] += 1

    logging.info(f"OpenAI project cleanup completed: {stats}")
    return stats