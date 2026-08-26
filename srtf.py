from jobs import JOBS

def run_srtf():
    remaining = {j["job_id"]: j["burst_time"] for j in JOBS}
    completion = {}
    time = 0
    dispatch_order = []

    while len(completion) < len(JOBS):
        ready = [j for j in JOBS
                 if j["job_id"] not in completion
                 and j["arrival_time"] <= time
                 and remaining[j["job_id"]] > 0]
        if not ready:
            time = min(j["arrival_time"] for j in JOBS
                       if j["job_id"] not in completion and j["arrival_time"] > time)
            continue

        # SRTF: shortest remaining time; ties -> earlier arrival -> lower job_id.
        job = min(ready, key=lambda j: (remaining[j["job_id"]], j["arrival_time"], j["job_id"]))
        if not dispatch_order or dispatch_order[-1] != job["job_id"]:
            dispatch_order.append(job["job_id"])

        remaining[job["job_id"]] -= 1
        time += 1
        if remaining[job["job_id"]] == 0:
            completion[job["job_id"]] = time

    results = []
    for job in JOBS:
        c = completion[job["job_id"]]
        turnaround = c - job["arrival_time"]
        waiting = turnaround - job["burst_time"]
        results.append((job["job_id"], waiting, turnaround, c - job["burst_time"], c))
    return results, dispatch_order

if __name__ == "__main__":
    rows, order = run_srtf()
    print("SRTF")
    print("job_id  waiting  turnaround")
    for row in rows:
        print(f"{row[0]:7} {row[1]:7} {row[2]:11}")
    print(f"Average waiting time: {sum(r[1] for r in rows)/len(rows):.3f}")
    print(f"Average turnaround time: {sum(r[2] for r in rows)/len(rows):.3f}")
    print("Dispatch changes:", " -> ".join(order))
