import matplotlib.pyplot as plt

processes = []

with open("input.txt", "r") as file:
    for line in file:
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        name, at, bt, priority = line.split()

        at = int(at)
        bt = int(bt)
        priority = int(priority)

        if at < 0 or bt <= 0:
            raise ValueError("Invalid process data.")

        processes.append((name, at, bt, priority))

if not processes:
    raise ValueError("No processes found.")


def scheduling(data, method):
    remaining = data.copy()
    time = 0
    results = []
    chart = []

    while remaining:
        ready = [p for p in remaining if p[1] <= time]

        if not ready:
            next_time = min(p[1] for p in remaining)
            chart.append(("Idle", time, next_time))
            time = next_time
            continue

        if method == "FCFS":
            job = min(ready, key=lambda p: (p[1], data.index(p)))
        else:
            job = min(ready, key=lambda p: (p[2], p[1], data.index(p)))

        name, at, bt, priority = job

        start = time
        time += bt
        ct = time

        wt = start - at
        tat = ct - at

        results.append((name, bt, wt, tat, ct))
        chart.append((name, start, ct))

        remaining.remove(job)

    print(f"\\n===== {method} RESULTS =====")
    print("Process | BT | WT | TAT | CT")

    for name, bt, wt, tat, ct in sorted(results):
        print(f"{name:^7} | {bt:^2} | {wt:^2} | {tat:^3} | {ct:^2}")

    print("-----------------------------")

    print("Average WT:",
          round(sum(r[2] for r in results) / len(results), 2))

    print("Average TAT:",
          round(sum(r[3] for r in results) / len(results), 2))

    plt.figure(figsize=(10, 2))

    for name, start, end in chart:
        plt.barh(0, end - start, left=start)
        plt.text((start + end) / 2, 0, name,
                 ha="center", va="center")

    plt.title(method + " Gantt Chart")
    plt.xlabel("CPU Time")
    plt.yticks([])
    plt.xlim(0, time)
    plt.grid(axis="x")
    plt.show()


scheduling(processes, "FCFS")
scheduling(processes, "SJF")

print("\\nScheduling Completed Successfully!")
