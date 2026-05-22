import time
from typing import List, Any, Dict

def filter_valid_data(data_list: List[Any]) -> List[Any]:
    """
    Filter none and empty invalid data with optimized list comprehension
    """
    start_ts = time.perf_counter()
    cleaned_data = [item for item in data_list if item is not None and item != ""]
    cost_time = time.perf_counter() - start_ts

    print(f"Data filter finished | Cost: {cost_time:.8f}s | Valid count: {len(cleaned_data)}")
    return cleaned_data

def analyze_code_complexity(code_content: str) -> Dict[str, Any]:
    """
    Analyze basic code complexity and formatting specification
    """
    line_total = len(code_content.splitlines())
    blank_line_num = code_content.count("\n\n")
    comment_line_num = code_content.count("#")

    complexity_ratio = round(blank_line_num / line_total, 4) if line_total > 0 else 0
    spec_status = "PASS" if complexity_ratio < 0.3 else "NEED_OPTIMIZE"

    return {
        "total_lines": line_total,
        "blank_lines": blank_line_num,
        "comment_lines": comment_line_num,
        "complexity_ratio": complexity_ratio,
        "spec_status": spec_status
    }

def batch_optimize_iteration(origin_list: List[int]) -> List[int]:
    """
    Optimize iterative traversal and data deduplication
    """
    start_ts = time.perf_counter()
    optimized_result = list(set(origin_list))
    optimized_result.sort()
    cost_time = time.perf_counter() - start_ts

    print(f"Iteration optimize finished | Cost: {cost_time:.8f}s")
    return optimized_result

if __name__ == "__main__":
    test_dataset = [2, 1, None, 3, 2, "", 5, 1, 4]
    filter_valid_data(test_dataset)
    batch_optimize_iteration([9, 1, 3, 2, 9, 5])