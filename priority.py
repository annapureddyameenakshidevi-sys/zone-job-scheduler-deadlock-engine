from jobs import JOBS

def run_priority(aging=False):
    time = 0
    done = set()
    results = []

    while len(done) < len(JOBS):
        ready = [j for j in JOBS if j["job_id"] not in done and j["arrival_time"] <= time]
        if not ready:
            time = min(j["arrival_time"] for j in JOBS if j["job_id"] not in done)
            continue

        def effective_priority(job):
            if not aging:
                return job["priority"]
            waited = time - job["arrival_time"]
            return max(1, job["priority"] - waited // 3)

        # Lower effective priority is better.
        # Ties: earlier arrival_time, then lower job_id.
        job = min(ready, key=lambda j: (
            effective_priority(j), j["arrival_time"], j["job_id"]
        ))
        start = time
        completion = start + job["burst_time"]
        waiting = start - job["arrival_time"]
        turnaround = completion - job["arrival_time"]
        results.append((job["job_id"], waiting, turnaround, start, completion))
        done.add(job["job_id"])
        time = completion

    return results

if __name__ == "__main__":
    for aging in (False, True):
        rows = run_priority(aging)
        title = "Priority with aging" if aging else "Priority without aging"
        print(title)
        print("job_id  waiting  turnaround")
        for row in rows:
            print(f"{row[0]:7} {row[1]:7} {row[2]:11}")
        print(f"Average waiting time: {sum(r[1] for r in rows)/len(rows):.3f}")
        print(f"Longest-waiting job: {max(rows, key=lambda r: r[1])[0]}")
        print()
