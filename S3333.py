import matplotlib.pyplot as plt

processes = []
n = int(input("Enter number of processes: "))

for i in range(n):
    print(f"\nProcess P{i + 1}")
    at = int(input("Arrival Time: "))
    bt = int(input("Burst Time: "))
    processes.append((f"P{i + 1}", at, bt, i))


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
        else:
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

    print(f"\n===== {method} RESULTS =====")
    print("Process | BT | WT | TAT | CT")
    for process, bt, wt, tat, ct in sorted(results):
        print(f"{process:^7} | {bt:^2} | {wt:^2} | {tat:^3} | {ct:^2}")

    print("-----------------------------")
    print("Average WT:", round(sum(result[2] for result in results) / len(results), 2))
    print("Average TAT:", round(sum(result[3] for result in results) / len(results), 2))

    for name, start, end in chart:
        plt.barh(0, end - start, left=start)
        plt.text((start + end) / 2, 0, name, ha="center", va="center")

    plt.title(method + " Gantt Chart")
    plt.xlabel("CPU Time")
    plt.yticks([])
    plt.xlim(0, time)
    plt.grid(axis="x")
    plt.show()


if n <= 0:
    raise ValueError("Number of processes must be greater than zero.")

scheduling(processes, "FCFS")
scheduling(processes, "SJF")

print("\nScheduling Completed Successfully!")