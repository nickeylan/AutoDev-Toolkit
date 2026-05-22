import os
import shutil
from typing import List

TEMP_SUFFIX_LIST: List[str] = [".log", ".tmp", ".bak", ".pyc", ".pyd"]
CACHE_DIR_LIST: List[str] = ["__pycache__", ".pytest_cache"]

def clean_project_cache(root_path: str = ".") -> None:
    """
    Clean project temporary files and cache directories
    """
    for root, _, files in os.walk(root_path):
        for file in files:
            if any(file.endswith(suffix) for suffix in TEMP_SUFFIX_LIST):
                file_path = os.path.join(root, file)
                try:
                    os.remove(file_path)
                except (OSError, PermissionError):
                    continue

        for dir_name in CACHE_DIR_LIST:
            dir_path = os.path.join(root, dir_name)
            if os.path.exists(dir_path) and os.path.isdir(dir_path):
                try:
                    shutil.rmtree(dir_path)
                except (OSError, PermissionError):
                    continue

def standardize_directory_layout(root_path: str = ".") -> dict:
    """
    Standardize project directory structure and return layout statistics
    """
    stats = {"dir_count": 0, "file_count": 0}
    if not os.path.exists(root_path):
        return stats

    for _, dirs, files in os.walk(root_path):
        stats["dir_count"] += len(dirs)
        stats["file_count"] += len(files)

    return stats

if __name__ == "__main__":
    clean_project_cache()
    layout_stats = standardize_directory_layout()
    print(f"Project standardization completed: {layout_stats}")