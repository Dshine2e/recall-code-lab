import sys

data = sys.stdin.read().split()
n, k, t = int(data[0]), int(data[1]), int(data[2])
pos = 3
finished = []
dnf = err = over = 0
for _ in range(n):
    bib = data[pos]
    times = list(map(int, data[pos + 1:pos + 1 + k]))
    pos += 1 + k
    if -1 in times:
        dnf += 1
    elif any(times[i] >= times[i + 1] for i in range(k - 1)):
        err += 1
    elif times[-1] > t:
        over += 1
    else:
        finished.append(bib)
print(" ".join(finished) if finished else "NONE")
print("DNF", dnf, "ERROR", err, "OVER", over)
