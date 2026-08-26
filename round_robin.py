from collections import deque
from jobs import JOBS

def run_round_robin(quantum):
    remaining = {j["job_id"]: j["burst_time"] for j in JOBS}
    completion = {}
    queue = deque()
    time = 0
    next_index = 0
    dispatch_order = []

    while queue or next_index < len(JOBS):
        if not queue:
            time = max(time, JOBS[next_index]["arrival_time"])
            while next_index < len(JOBS) and JOBS[next_index]["arrival_time"] <= time:
                queue.append(JOBS[next_index]["job_id"])
                next_index += 1

        job_id = queue.popleft()
        dispatch_order.append(job_id)
        run_for = min(quantum, remaining[job_id])
        time += run_for
        remaining[job_id] -= run_for

        # Boundary rule required by the task:
        # arrivals at exactly this tick enter before the expired job is re-read.
        while next_index < len(JOBS) and JOBS[next_index]["arrival_time"] <= time:
            queue.append(JOBS[next_index]["job_id"])
            next_index += 1

        if remaining[job_id] > 0:
            queue.append(job_id)
        else:
            completion[job_id] = time

    rows = []
    for job in JOBS:
        c = completion[job["job_id"]]
        turnaround = c - job["arrival_time"]
        waiting = turnaround - job["burst_time"]
        rows.append((job["job_id"], waiting, turnaround, c - job["burst_time"], c))

    context_switches = sum(
        1 for a, b in zip(dispatch_order, dispatch_order[1:]) if a != b
    )
    return rows, dispatch_order, context_switches

if __name__ == "__main__":
    for quantum in (3, 6):
        rows, order, switches = run_round_robin(quantum)
        print(f"Round Robin, quantum={quantum}")
        print("job_id  waiting  turnaround")
        for row in rows:
            print(f"{row[0]:7} {row[1]:7} {row[2]:11}")
        print(f"Average waiting time: {sum(r[1] for r in rows)/len(rows):.3f}")
        print(f"Average turnaround time: {sum(r[2] for r in rows)/len(rows):.3f}")
        print(f"Context switches/job changes: {switches}")
        print("Dispatch order:", " -> ".join(order))
        print()
