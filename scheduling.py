"""CPU scheduling simulator: FCFS (non-preemptive) and Round Robin (preemptive).

Run: python scheduling.py
"""
from collections import deque


def fcfs(procs):
    """First Come First Serve. procs: list of (name, arrival, burst).
    Returns (gantt, completion) where gantt is [(label, start, end)]."""
    gantt, completion, time = [], {}, 0
    # Ties on arrival keep input order (sorted() is stable).
    for name, arrival, burst in sorted(procs, key=lambda p: p[1]):
        if time < arrival:  # CPU sits idle until the next process arrives
            gantt.append(("idle", time, arrival))
            time = arrival
        gantt.append((name, time, time + burst))
        time += burst
        completion[name] = time
    return gantt, completion


def round_robin(procs, quantum):
    """Round Robin with the given time quantum. Same return shape as fcfs()."""
    pending = deque(sorted(procs, key=lambda p: p[1]))  # not yet arrived
    remaining = {name: burst for name, _, burst in procs}
    ready, gantt, completion, time = deque(), [], {}, 0

    def admit(now):
        # Move every process that has arrived by `now` into the ready queue.
        while pending and pending[0][1] <= now:
            ready.append(pending.popleft()[0])

    admit(time)
    while ready or pending:
        if not ready:  # nothing ready: jump to the next arrival
            nxt = pending[0][1]
            gantt.append(("idle", time, nxt))
            time = nxt
            admit(time)
            continue
        name = ready.popleft()
        run = min(quantum, remaining[name])
        # Merge consecutive slices of the same process into one Gantt block.
        if gantt and gantt[-1][0] == name and gantt[-1][2] == time:
            gantt[-1] = (name, gantt[-1][1], time + run)
        else:
            gantt.append((name, time, time + run))
        time += run
        remaining[name] -= run
        # Arrivals during this slice queue up before the preempted process.
        admit(time)
        if remaining[name]:
            ready.append(name)
        else:
            completion[name] = time
    return gantt, completion


def metrics(procs, completion):
    """Per-process turnaround/waiting times: TAT = CT - AT, WT = TAT - BT."""
    rows = []
    for name, arrival, burst in procs:
        tat = completion[name] - arrival
        rows.append((name, arrival, burst, completion[name], tat, tat - burst))
    return rows


def print_gantt(gantt):
    bar, times = "|", str(gantt[0][1])
    for label, start, end in gantt:
        width = max(len(label), len(str(end))) + 2
        bar += label.center(width) + "|"
        times = times.ljust(len(bar) - 1) + str(end)
    print(bar)
    print(times)


def report(title, procs, gantt, completion):
    print(f"\n=== {title} ===")
    print("Gantt Chart:")
    print_gantt(gantt)
    rows = metrics(procs, completion)
    print(f"\n{'Process':<8}{'AT':>5}{'BT':>5}{'CT':>5}{'TAT':>6}{'WT':>5}")
    for r in rows:
        print(f"{r[0]:<8}{r[1]:>5}{r[2]:>5}{r[3]:>5}{r[4]:>6}{r[5]:>5}")
    n = len(rows)
    print(f"Average Waiting Time:    {sum(r[5] for r in rows) / n:.2f}")
    print(f"Average Turnaround Time: {sum(r[4] for r in rows) / n:.2f}")


def read_int(prompt, minimum):
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
        except ValueError:
            pass
        print(f"  Please enter a whole number >= {minimum}.")


def main():
    n = read_int("Number of processes: ", 1)
    procs = []
    for i in range(1, n + 1):
        arrival = read_int(f"P{i} arrival time: ", 0)
        burst = read_int(f"P{i} burst time: ", 1)
        procs.append((f"P{i}", arrival, burst))
    quantum = read_int("Time quantum (Round Robin): ", 1)

    report("FCFS (Non-Preemptive)", procs, *fcfs(procs))
    report(f"Round Robin (Preemptive, q={quantum})", procs, *round_robin(procs, quantum))


if __name__ == "__main__":
    main()
