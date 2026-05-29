import time
import logging
from typing import List, Any, Dict

logging.basicConfig(level=logging.INFO, format="[Optimizer] %(message)s")

def filter_valid_data(data_list: List[Any]) -> List[Any]:
    start = time.perf_counter()
    cleaned = []
    for item in data_list:
        if item is None:
            continue
        if isinstance(item, str) and item.strip() == "":
            continue
        cleaned.append(item)
    cost = round(time.perf_counter() - start, 6)
    logging.info(f"Filter finished: input={len(data_list)}, output={len(cleaned)}, time={cost}s")
    return cleaned

def analyze_code_complexity(code_content: str) -> Dict[str, Any]:
    if not isinstance(code_content, str):
        return {"total_lines":0,"blank_lines":0,"comment_lines":0,"ratio":0.0,"status":"NO_DATA"}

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
        logging.warning("Input must be a list")
        return []

    start = time.perf_counter()
    optimized = sorted(list(set(origin_list)))
    cost = round(time.perf_counter() - start, 6)
    logging.info(f"Optimization finished: orig={len(origin_list)}, unique={len(optimized)}, time={cost}s")
    return optimized

if __name__ == "__main__":
    filter_valid_data([1, None, "", "   ", 2, 3])
    batch_optimize_iteration([9,1,3,2,9,5,2,3,1,5])