from jobs import JOBS

def run_sjf():
    time = 0
    done = set()
    results = []
    while len(done) < len(JOBS):
        ready = [j for j in JOBS if j["job_id"] not in done and j["arrival_time"] <= time]
        if not ready:
            time = min(j["arrival_time"] for j in JOBS if j["job_id"] not in done)
            continue
        # SJF is non-preemptive. Tie rule: burst, earlier arrival, lower job_id.
        job = min(ready, key=lambda j: (j["burst_time"], j["arrival_time"], j["job_id"]))
        start = time
        completion = start + job["burst_time"]
        waiting = start - job["arrival_time"]
        turnaround = completion - job["arrival_time"]
        results.append((job["job_id"], waiting, turnaround, start, completion))
        done.add(job["job_id"])
        time = completion
    return results

if __name__ == "__main__":
    rows = run_sjf()
    print("Non-preemptive SJF")
    print("job_id  waiting  turnaround")
    for row in rows:
        print(f"{row[0]:7} {row[1]:7} {row[2]:11}")
    print(f"Average waiting time: {sum(r[1] for r in rows)/len(rows):.3f}")
    print(f"Average turnaround time: {sum(r[2] for r in rows)/len(rows):.3f}")
