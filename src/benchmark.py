import time
import statistics
from typing import Callable, List, Dict, Any

def benchmark_func(func: Callable, run_times: int = 5, *args, **kwargs) -> Dict[str, Any]:
    if run_times < 1:
        run_times = 1

    records: List[float] = []

    for _ in range(run_times):
        try:
            start = time.perf_counter()
            func(*args, **kwargs)
            end = time.perf_counter()
            records.append(end - start)
        except Exception:
            continue

    if not records:
        return {"runs": 0, "avg": 0, "min": 0, "max": 0, "stdev": 0}

    avg = statistics.mean(records)
    return {
        "runs": len(records),
        "avg": round(avg, 8),
        "min": round(min(records), 8),
        "max": round(max(records), 8),
        "stdev": round(statistics.stdev(records) if len(records) > 1 else 0.0, 8)
    }

def sample_calculation(num: int) -> int:
    if not isinstance(num, int) or num < 0:
        return 0
    return sum(i ** 2 for i in range(num))

if __name__ == "__main__":
    res = benchmark_func(sample_calculation, 5, 1000)
    print("Benchmark:", res)