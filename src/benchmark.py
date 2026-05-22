import time
import statistics
from typing import Callable, List, Dict, Any

def benchmark_func(func: Callable, run_times: int = 5, *args, **kwargs) -> Dict[str, Any]:
    """
    Benchmark function execution performance with multiple runs
    """
    cost_records: List[float] = []

    for _ in range(run_times):
        start = time.perf_counter()
        func(*args, **kwargs)
        end = time.perf_counter()
        cost_records.append(end - start)

    return {
        "run_times": run_times,
        "avg_cost": round(statistics.mean(cost_records), 8),
        "min_cost": round(min(cost_records), 8),
        "max_cost": round(max(cost_records), 8),
        "stdev": round(statistics.stdev(cost_records) if len(cost_records) > 1 else 0, 8)
    }

def sample_calculation(num: int) -> int:
    """
    Sample computing function for benchmark verification
    """
    return sum(i ** 2 for i in range(num))

if __name__ == "__main__":
    result = benchmark_func(sample_calculation, 5, 1000)
    print("Function Benchmark Result:", result)