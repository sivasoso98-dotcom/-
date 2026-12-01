import matplotlib.pyplot as plt

processes = []

with open("input.txt") as file:
    for line in file:
        if line.strip() and not line.startswith("#"):
            name, at, bt, priority = line.split()
            processes.append(
                (name, int(at), int(bt))
            )


def scheduling(method):
    waiting = processes.copy()
    time = 0
    results = []
    chart = []

    while waiting:
        ready = []

        for p in waiting:
            if p[1] <= time:
                ready.append(p)

        if not ready:
            next_time = min(p[1] for p in waiting)
            chart.append(("Idle", time, next_time))
            time = next_time
            continue

        job = ready[0]

        for p in ready:
            if method == "FCFS":
                if p[1] < job[1]:
                    job = p
            else:
                if p[2] < job[2]:
                    job = p

        name, at, bt = job
        start = time
        time = time + bt

        ct = time
        wt = start - at
        tat = ct - at

        results.append(
            (name, bt, wt, tat, ct)
        )
        chart.append((name, start, ct))
        waiting.remove(job)

    print("\\n", method, "Results")
    print("Process  BT  WT  TAT  CT")

    for row in results:
        print(*row)

    avg_wt = sum(r[2] for r in results) / len(results)
    avg_tat = sum(r[3] for r in results) / len(results)

    print("Average WT:", round(avg_wt, 2))
    print("Average TAT:", round(avg_tat, 2))

    plt.figure(figsize=(8, 2))

    for name, start, end in chart:
        plt.barh(0, end - start, left=start)
        middle = (start + end) / 2
        plt.text(middle, 0, name, ha="center")

    plt.title(method + " Gantt Chart")
    plt.xlabel("CPU Time")
    plt.yticks([])
    plt.grid(axis="x")
    plt.show()


scheduling("FCFS")
scheduling("SJF")
