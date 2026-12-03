import matplotlib.pyplot as plt
from pathlib import Path

p = [x.split() for x in Path(__file__).with_name("input.txt").read_text().splitlines()
     if x.strip() and not x.strip().startswith("#")]
p = [[n, int(a), int(b)] for n, a, b, *_ in p]

for alg in ["FCFS", "SJF"]:
    q = sorted(p, key=lambda x: x[1])
    t = 0
    wt, tat, names = [], [], []

    while q:
        ready = [x for x in q if x[1] <= t]
        if not ready:
            t = q[0][1]
            ready = [q[0]]

        x = ready[0] if alg == "FCFS" else min(ready, key=lambda x: x[2])
        q.remove(x)
        n, a, b = x
        wt.append(t - a)
        start = t
        t += b
        tat.append(t - a)
        names.append((n, start, b))

    print(alg, "Avg WT:", sum(wt) / len(wt),
          "Avg TAT:", sum(tat) / len(tat))

    for n, s, b in names:
        plt.barh(alg, b, left=s)
        plt.text(s + b / 2, alg, n, ha="center")

plt.xlabel("Time")
plt.title("FCFS and SJF")
plt.show()
