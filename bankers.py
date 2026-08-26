AVAILABLE = [3, 3, 2]
MAX_NEED = {
    "P0": [7, 5, 3],
    "P1": [3, 2, 2],
    "P2": [9, 0, 2],
    "P3": [2, 2, 2],
}
ALLOCATION = {
    "P0": [0, 1, 0],
    "P1": [2, 0, 0],
    "P2": [3, 0, 2],
    "P3": [2, 1, 1],
}

def compute_need():
    return {
        p: [MAX_NEED[p][i] - ALLOCATION[p][i] for i in range(3)]
        for p in MAX_NEED
    }

def safety_algorithm(available, allocation, need):
    work = available[:]
    finish = {p: False for p in allocation}
    sequence = []

    while True:
        progress = False
        for p in allocation:
            if not finish[p] and all(need[p][i] <= work[i] for i in range(3)):
                work = [work[i] + allocation[p][i] for i in range(3)]
                finish[p] = True
                sequence.append(p)
                progress = True
        if not progress:
            break

    return all(finish.values()), sequence

def check_request(process, request):
    need = compute_need()
    if any(request[i] > AVAILABLE[i] for i in range(3)):
        return False, "Denied: request exceeds Available."
    if any(request[i] > need[process][i] for i in range(3)):
        return False, "Denied: request exceeds process Need."

    available2 = [AVAILABLE[i] - request[i] for i in range(3)]
    allocation2 = {p: row[:] for p, row in ALLOCATION.items()}
    need2 = {p: row[:] for p, row in need.items()}

    allocation2[process] = [
        allocation2[process][i] + request[i] for i in range(3)
    ]
    need2[process] = [
        need2[process][i] - request[i] for i in range(3)
    ]

    safe, sequence = safety_algorithm(available2, allocation2, need2)
    if safe:
        return True, f"Granted; safe sequence: {' -> '.join(sequence)}"
    return False, "Denied: granting the request would make the state unsafe."

if __name__ == "__main__":
    need = compute_need()
    print("Need matrix:")
    for p, row in need.items():
        print(p, row)

    safe, sequence = safety_algorithm(AVAILABLE, ALLOCATION, need)
    print(f"Initial state safe: {safe}")
    print("Safe sequence:", " -> ".join(sequence))

    for p, request in (("P1", [1, 0, 2]), ("P0", [2, 0, 2])):
        granted, message = check_request(p, request)
        print(f"{p} request {request}: {'GRANT' if granted else 'DENY'}")
        print(message)
