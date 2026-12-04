"""Banker's Algorithm: checks whether a system is in a safe state.

Run: python bankers.py
"""


def safe_sequence(allocation, maximum, available):
    """Returns (need, sequence). sequence is None when the state is unsafe."""
    n = len(allocation)
    need = [[m - a for m, a in zip(maximum[i], allocation[i])] for i in range(n)]
    work, finished, sequence = list(available), [False] * n, []
    # Keep scanning until a full pass finds no process whose need fits in work.
    progress = True
    while progress:
        progress = False
        for i in range(n):
            if not finished[i] and all(nd <= w for nd, w in zip(need[i], work)):
                # Pretend Pi runs to completion and releases what it holds.
                work = [w + a for w, a in zip(work, allocation[i])]
                finished[i] = True
                sequence.append(i)
                progress = True
    return need, (sequence if all(finished) else None)


def read_row(prompt, size):
    while True:
        parts = input(prompt).split()
        if len(parts) == size and all(p.isdigit() for p in parts):
            return [int(p) for p in parts]
        print(f"  Please enter {size} non-negative whole numbers separated by spaces.")


def read_count(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("  Please enter a whole number >= 1.")


def print_matrix(title, matrix):
    print(f"\n{title}:")
    for i, row in enumerate(matrix):
        print(f"  P{i}: " + " ".join(f"{v:>3}" for v in row))


def main():
    n = read_count("Number of processes: ")
    m = read_count("Number of resources: ")
    print(f"\nAllocation matrix ({m} values per process):")
    allocation = [read_row(f"  P{i}: ", m) for i in range(n)]
    print(f"\nMaximum matrix ({m} values per process):")
    maximum = []
    for i in range(n):
        row = read_row(f"  P{i}: ", m)
        while any(mx < a for mx, a in zip(row, allocation[i])):
            print("  Maximum cannot be less than allocation.")
            row = read_row(f"  P{i}: ", m)
        maximum.append(row)
    available = read_row(f"\nAvailable resources ({m} values): ", m)

    need, sequence = safe_sequence(allocation, maximum, available)
    print_matrix("Need matrix (Max - Allocation)", need)
    if sequence is None:
        print("\nThe system is in an UNSAFE state. No safe sequence exists.")
    else:
        print("\nThe system is in a SAFE state.")
        print("Safe sequence: " + " -> ".join(f"P{i}" for i in sequence))


if __name__ == "__main__":
    main()
