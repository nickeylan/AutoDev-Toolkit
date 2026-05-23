import time
from typing import List, Any, Dict

def filter_valid_data(data_list: List[Any]) -> List[Any]:
    start_ts = time.perf_counter()
    cleaned = []

    for item in data_list:
        if item is None:
            continue
        if isinstance(item, str) and item.strip() == "":
            continue
        cleaned.append(item)

    cost_time = time.perf_counter() - start_ts
    print(f"Filter | elapsed={cost_time:.6f} | input={len(data_list)} | output={len(cleaned)}")
    return cleaned

def analyze_code_complexity(code_content: str) -> Dict[str, Any]:
    if not isinstance(code_content, str):
        return {"total_lines": 0, "blank_lines": 0, "comment_lines": 0, "complexity_ratio": 0.0, "status": "NO_DATA"}

    lines = code_content.splitlines()
    total = len(lines)
    blanks = sum(1 for line in lines if line.strip() == "")
    comments = sum(1 for line in lines if line.strip().startswith("#"))
    ratio = round(blanks / total, 4) if total > 0 else 0.0
    status = "PASS" if ratio < 0.3 else "REVIEW"

    return {
        "total_lines": total,
        "blank_lines": blanks,
        "comment_lines": comments,
        "complexity_ratio": ratio,
        "status": status
    }

def batch_optimize_iteration(origin_list: List[int]) -> List[int]:
    if not isinstance(origin_list, list):
        return []

    start_ts = time.perf_counter()
    optimized = sorted(list(set(origin_list)))
    cost_time = time.perf_counter() - start_ts
    print(f"Optimize | elapsed={cost_time:.6f} | original={len(origin_list)} | unique={len(optimized)}")
    return optimized

if __name__ == "__main__":
    filter_valid_data([1, None, 2, "", "   ", 3])
    batch_optimize_iteration([9, 1, 3, 2, 9, 5])