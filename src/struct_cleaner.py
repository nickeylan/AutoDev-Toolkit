import os
import shutil
import stat
import json
import logging
from typing import List, Dict

logging.basicConfig(level=logging.INFO, format="[StructCleaner] %(message)s")

TEMP_SUFFIXES: List[str] = [".log", ".tmp", ".bak", ".pyc", ".pyd", ".pyo"]
CACHE_DIRS: List[str] = ["__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"]
PROTECTED_PATHS: List[str] = [".git", ".github", "venv", ".venv", "root", "boot", "etc"]
SAFE_ROOTS: List[str] = ["Users", "Projects", "Dev", "Workspace", "Code", "AutoDev-Toolkit"]

def _remove_readonly(func, path, exc_info):
    os.chmod(path, stat.S_IWRITE)
    func(path)

def is_safe_path(path: str) -> bool:
    parts = os.path.abspath(path).split(os.sep)
    return any(safe in parts for safe in SAFE_ROOTS)

def clean_project_cache(root_path: str = ".") -> Dict[str, int]:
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
            if any(file.endswith(suf) for suf in TEMP_SUFFIXES):
                try:
                    fp = os.path.join(current_dir, file)
                    os.remove(fp)
                    stats["files_removed"] += 1
                except Exception:
                    stats["skipped"] += 1

        for dn in dirs:
            if dn in CACHE_DIRS:
                try:
                    dp = os.path.join(current_dir, dn)
                    shutil.rmtree(dp, onerror=_remove_readonly)
                    stats["dirs_removed"] += 1
                except Exception:
                    stats["skipped"] += 1

    logging.info(f"Clean completed: {stats}")

    try:
        with open("runtime.json", "w", encoding="utf-8") as f:
            json.dump({"last_clean": stats, "version": "1.0.5"}, f, indent=2)
    except Exception:
        logging.warning("Failed to save runtime data")

    return stats

def standardize_directory_layout(root_path: str = ".") -> Dict[str, int]:
    stats = {"dir_count": 0, "file_count": 0}
    root = os.path.abspath(root_path)
    if not os.path.isdir(root):
        return stats
    for _, dirs, files in os.walk(root):
        stats["dir_count"] += len(dirs)
        stats["file_count"] += len(files)
    return stats

if __name__ == "__main__":
    clean_project_cache()