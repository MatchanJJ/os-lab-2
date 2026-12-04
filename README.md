Mark Jade Palma CS19L(3622)

# Second Laboratory Exam: CPU Scheduling and Banker's Algorithm

Two console programs in Python 3 (standard library only, no installs).

| File | What it does |
|------|--------------|
| `scheduling.py` | Simulates **FCFS** (non-preemptive) and **Round Robin** (preemptive). Prints a Gantt chart, per-process CT/TAT/WT, average waiting time and average turnaround time. |
| `bankers.py` | Runs the **Banker's safety algorithm**. Prints the Need matrix, whether the system is safe or unsafe, and the safe sequence. |
| `samples/` | Sample input and output for both programs. |
| `test_lab.py` | Unit tests. |

## How to run

```sh
python scheduling.py
python bankers.py
```

Each program asks for its input in the console.

**scheduling.py** asks for the number of processes, then the arrival time and burst time of each process, then the time quantum used by Round Robin.

**bankers.py** asks for the number of processes and resources, then each row of the Allocation matrix and the Maximum matrix (values separated by spaces), then the Available vector.

To replay a sample instead of typing:

```sh
python scheduling.py < samples/scheduling_input.txt
python bankers.py < samples/bankers_input.txt
```

To run the tests:

```sh
python -m unittest -v
```

## Notes

- Turnaround Time = Completion Time - Arrival Time; Waiting Time = Turnaround Time - Burst Time.
- If the CPU has nothing to run, the Gantt chart shows an `idle` block.
- In Round Robin, a process that arrives during a time slice joins the ready queue before the process that was just preempted.
