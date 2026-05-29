import time
import json
import statistics
import logging
from typing import Callable, List, Dict, Any

logging.basicConfig(level=logging.INFO, format="[Benchmark] %(message)s")

def benchmark_func(func: Callable, run_times: int = 5, export: bool = False, *args, **kwargs) -> Dict[str, Any]:
    if run_times < 1:
        run_times = 1

    records: List[float] = []
    for _ in range(run_times):
        try:
            s = time.perf_counter()
            func(*args, **kwargs)
            e = time.perf_counter()
            records.append(e - s)
        except Exception as e:
            logging.warning(f"Run failed: {str(e)}")
            continue

    if not records:
        return {"runs":0,"avg":0,"min":0,"max":0,"stdev":0}

    res = {
        "runs": len(records),
        "avg": round(statistics.mean(records),8),
        "min": round(min(records),8),
        "max": round(max(records),8),
        "stdev": round(statistics.stdev(records) if len(records)>1 else 0.0,8)
    }

    if export:
        try:
            with open("benchmark_result.json","w",encoding="utf-8") as f:
                json.dump(res,f,indent=2)
            logging.info("Result exported to benchmark_result.json")
        except Exception as e:
            logging.error(f"Export failed: {str(e)}")

    logging.info(f"Benchmark finished: {res}")
    return res

def sample_calculation(num: int) -> int:
    if not isinstance(num, int) or num < 0:
        return 0
    return sum(i**2 for i in range(num))

if __name__ == "__main__":
    benchmark_func(sample_calculation, 5, True, 1000)