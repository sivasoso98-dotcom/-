import matplotlib.pyplot as plt
from pathlib import Path

# Read processes from input.txt (same folder as this Python file)
processes = []
input_file = Path(__file__).with_name("input.txt")

with open(input_file, "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        parts = line.split()
        if len(parts) != 4:
            raise ValueError(f"Invalid line in input.txt: {line}")

        name, at, bt, priority = parts
        at = int(at)
        bt = int(bt)
        priority = int(priority)  # Read from file; not used by FCFS or SJF

        if at < 0 or bt <= 0:
            raise ValueError(f"Invalid arrival/burst time: {line}")

        # The last value keeps the original order for tie-breaking
        processes.append((name, at, bt, len(processes)))

if not processes:
    raise ValueError("No processes found in input.txt.")


def scheduling(data, method):
    remaining = data.copy()
    time = 0
    results = []
    chart = []

    while remaining:
        ready = [process for process in remaining if process[1] <= time]

        if not ready:
            next_time = min(process[1] for process in remaining)
            chart.append(("Idle", time, next_time))
            time = next_time
            continue

        if method == "FCFS":
            job = min(ready, key=lambda process: (process[1], process[3]))
        else:  # SJF
            job = min(ready, key=lambda process: (process[2], process[1], process[3]))

        name, arrival_time, burst_time, _ = job
        start = time
        time += burst_time
        completion_time = time
        waiting_time = start - arrival_time
        turnaround_time = completion_time - arrival_time

        results.append((name, burst_time, waiting_time, turnaround_time, completion_time))
        chart.append((name, start, completion_time))
        remaining.remove(job)

    print(f"\\n===== {method} RESULTS =====")
    print("Process | BT | WT | TAT | CT")
    for process, bt, wt, tat, ct in sorted(results):
        print(f"{process:^7} | {bt:^2} | {wt:^2} | {tat:^3} | {ct:^2}")

    print("-----------------------------")
    print("Average WT:", round(sum(result[2] for result in results) / len(results), 2))
    print("Average TAT:", round(sum(result[3] for result in results) / len(results), 2))

    plt.figure()
    for name, start, end in chart:
        plt.barh(0, end - start, left=start)
        plt.text((start + end) / 2, 0, name, ha="center", va="center")

    plt.title(method + " Gantt Chart")
    plt.xlabel("CPU Time")
    plt.yticks([])
    plt.xlim(0, time)
    plt.grid(axis="x")
    plt.tight_layout()
    plt.show()


scheduling(processes, "FCFS")
scheduling(processes, "SJF")

print("\\nScheduling Completed Successfully!")
