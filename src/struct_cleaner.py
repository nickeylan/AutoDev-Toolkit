import os
import shutil
import stat
from typing import List, Dict

TEMP_SUFFIX_LIST: List[str] = [".log", ".tmp", ".bak", ".pyc", ".pyd", ".pyo"]
CACHE_DIR_LIST: List[str] = ["__pycache__", ".pytest_cache"]
PROTECTED_PATHS: List[str] = [".git", ".github", "venv", ".venv"]

def _remove_readonly(func, path, exc_info):
    os.chmod(path, stat.S_IWRITE)
    func(path)

def clean_project_cache(root_path: str = ".") -> Dict[str, int]:
    stats = {"files_removed": 0, "dirs_removed": 0, "skipped": 0}
    root = os.path.abspath(root_path)

    if not os.path.isdir(root):
        return stats

    for current_dir, dirs, files in os.walk(root):
        if any(protected in current_dir for protected in PROTECTED_PATHS):
            stats["skipped"] += 1
            continue

        for file in files:
            if any(file.endswith(suf) for suf in TEMP_SUFFIX_LIST):
                try:
                    file_path = os.path.join(current_dir, file)
                    os.remove(file_path)
                    stats["files_removed"] += 1
                except Exception:
                    stats["skipped"] += 1

        for dir_name in dirs:
            if dir_name in CACHE_DIR_LIST:
                try:
                    dir_path = os.path.join(current_dir, dir_name)
                    shutil.rmtree(dir_path, onerror=_remove_readonly)
                    stats["dirs_removed"] += 1
                except Exception:
                    stats["skipped"] += 1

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
    clean_result = clean_project_cache()
    structure = standardize_directory_layout()
    print("Cleanup:", clean_result)
    print("Structure:", structure)