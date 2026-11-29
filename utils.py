import time
from contextlib import contextmanager

class ProcedureTimer:
    def __init__(self, proc_name):
        self.total_time: int | None = None
        self.procedure_name: str = proc_name 

def calculate_speedup_factor(p1: ProcedureTimer, p2: ProcedureTimer):
    """Return how many times faster p1 is than p2."""
    return p2.total_time / p1.total_time

def calculate_percent_faster(p1: ProcedureTimer, p2: ProcedureTimer):
    return (calculate_speedup_factor(p1,p2) - 1) * 100

@contextmanager
def procedure_timer(proc_name: str):
    proc_timer = ProcedureTimer(proc_name)

    print(f"### Starting Procedure: {proc_name} ###")

    t1 = time.perf_counter_ns()
    try:
        yield proc_timer
    finally:
        t2 = time.perf_counter_ns()

        print(f"### Finished Procedure: {proc_name} ###")
        proc_timer.total_time = t2 - t1
        print(f"Procedure: '{proc_name}' took {proc_timer.total_time} nanoseconds\n")
