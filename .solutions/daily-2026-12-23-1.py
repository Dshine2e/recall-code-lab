import sys
data = sys.stdin.read().split()
n, d = int(data[0]), int(data[1])
w = [int(x) for x in data[2:2 + n]]
cnt = 0
best = -1
bi = bj = -1
for i in range(n):
    for j in range(i + 1, n):
        if abs(w[i] - w[j]) <= d:
            cnt += 1
            s = w[i] + w[j]
            if s > best:
                best = s
                bi, bj = i + 1, j + 1
print(cnt)
print(f"{bi} {bj}" if cnt else -1)
