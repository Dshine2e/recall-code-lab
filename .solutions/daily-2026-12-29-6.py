import sys

data = sys.stdin.buffer.read().split()
n, k, L = int(data[0]), int(data[1]), int(data[2])
diff = [0] * (L + 1)
for i in range(n):
    s = int(data[3 + 2 * i])
    e = int(data[4 + 2 * i])
    diff[s] += 1
    diff[e] -= 1
cur = 0
mx = 0
over = 0
run = 0
best = 0
best_start = -1
for t in range(L):
    cur += diff[t]
    if cur > mx:
        mx = cur
    if cur > k:
        over += 1
        run += 1
        if run > best:
            best = run
            best_start = t - run + 1
    else:
        run = 0
print(mx)
print(over)
print(best, best_start)
