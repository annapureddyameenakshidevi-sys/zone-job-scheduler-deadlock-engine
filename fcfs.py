from jobs import JOBS

def run_fcfs():
    time = 0
    results = []
    for job in JOBS:
        start = max(time, job["arrival_time"])
        completion = start + job["burst_time"]
        waiting = start - job["arrival_time"]
        turnaround = completion - job["arrival_time"]
        results.append((job["job_id"], waiting, turnaround, start, completion))
        time = completion
    return results

if __name__ == "__main__":
    rows = run_fcfs()
    print("FCFS")
    print("job_id  waiting  turnaround")
    for row in rows:
        print(f"{row[0]:7} {row[1]:7} {row[2]:11}")
    print(f"Average waiting time: {sum(r[1] for r in rows)/len(rows):.3f}")
    print(f"Average turnaround time: {sum(r[2] for r in rows)/len(rows):.3f}")
