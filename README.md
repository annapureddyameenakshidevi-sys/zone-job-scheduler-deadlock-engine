# Zone Job-Scheduler & Deadlock-Safety Engine

This repository implements the fixed compute core required by the assignment and provides the Part 2 cloud, security and IoT deployment blueprint.

## Repository structure

- `jobs.py` — the exact fixed 8-job input list.
- `fcfs.py` — First-Come, First-Served scheduling.
- `sjf.py` — non-preemptive Shortest Job First.
- `srtf.py` — Shortest Remaining Time First.
- `round_robin.py` — Round Robin with quantum 3 and 6.
- `priority.py` — non-preemptive priority scheduling with and without aging.
- `peterson.py` — race-condition demonstration and Peterson's Algorithm.
- `bankers.py` — Banker's safety algorithm and the two required requests.
- `memory_translation.py` — paging and segmentation address translation.
- `docs/architecture_blueprint.md` — Part 2 Tasks 9–14.

## Task 1: PCB mapping

`job_id` maps to the Process ID (PID).

`priority` maps to the scheduling priority; lower number means higher priority.

`arrival_time`, `burst_time`, and `zone` are simulation metadata used by the scheduling engine and are not PCB fields in this implementation.

## Task 2 results

### FCFS

Waiting times:

`0, 7, 10, 18, 22, 23, 28, 29`

Average waiting time: **17.125**

Average turnaround time: **22.625**

### Non-preemptive SJF

Waiting times:

`0, 4, 4, 12, 14, 17, 20, 33`

Average waiting time: **13.000**

Average turnaround time: **18.500**

### SRTF

Waiting times by original job list:

`20, 0, 33, 7, 1, 10, 1, 20`

Average waiting time: **11.500**

Average turnaround time: **17.000**

SRTF has the lowest average waiting time of these three algorithms.

## Task 3: Round Robin

The boundary convention is implemented exactly as required: when a quantum expires, arrivals at that exact tick are inserted before the expired job is re-read.

### Quantum 3

Average waiting time: **31.750**

Average turnaround time: **28.125**

Context switches/job changes: **16**

### Quantum 6

Average waiting time: **29.500**

Average turnaround time: **25.875**

Context switches/job changes: **10**

A real OS would normally pay more switching overhead with quantum 3 because it causes **16** job changes versus **10** with quantum 6. A context switch consumes CPU time and other kernel resources.

## Task 4: Priority scheduling

Without aging, the longest-waiting job is **Z3-J02**, with waiting time **33**.

With aging, the longest-waiting job is **Z2-J03**, with waiting time **29**.

Z3-J02's waiting time falls from **33** without aging to **23** with aging.

Aging rule used at each dispatch:

`effective_priority = max(1, priority - (ticks_waited // 3))`

Ties are broken by earlier `arrival_time`, then lower `job_id`.

## Task 5: Peterson's Algorithm

The shared Zone-B compute-credit counter starts at 100.

- Completed job consumes 40 credits.
- SLA-breach reimbursement adds 25 credits.
- Correct serialized result: **85**.

The unsynchronized version intentionally separates the read and write operations with a short delay so a race can be observed.

The protected version uses Peterson's two-thread `flag` and `turn` variables around the same read-modify-write critical section.

## Task 6: Banker's Algorithm

Need matrix:

```text
P0: [7, 4, 3]
P1: [1, 2, 2]
P2: [6, 0, 0]
P3: [0, 1, 1]
```

Initial state: **SAFE**

One valid safe sequence:

`P1 -> P3 -> P0 -> P2`

Requests are evaluated independently from the original state:

- P1 requests `[1, 0, 2]` — **GRANT**, resulting state is safe.
- P0 requests `[2, 0, 2]` — **DENY**, because the resulting state is unsafe.

## Task 7: Memory translation

Paging:

- 260 -> **5380**
- 1500 -> **2524**
- 3000 -> **10168**
- 5000 -> **PAGE FAULT**

Segmentation:

- `(0, 150)` -> **1150**
- `(2, 100)` -> **600**
- `(1, 350)` -> **SEGMENTATION FAULT**

## Task 8: Production choice

The production scheduling family selected is **SRTF** for this measured workload because its average waiting time is **11.500**, lower than SJF (**13.000**) and FCFS (**17.125**).

The other families are less suitable for this specific workload:

- FCFS: **17.125** average waiting time, so it is slower for waiting-time-sensitive jobs.
- SJF family: **13.000** for SJF, which is better than FCFS but still worse than measured SRTF.
- Round Robin: **29.500** average waiting time at quantum 6 and **31.750** at quantum 3; it also creates 10 or 16 job changes.
- Priority scheduling: useful when priority policy matters, but its measured non-aging average waiting time is **14.125**, above SRTF.

See `docs/architecture_blueprint.md` for Part 2.
