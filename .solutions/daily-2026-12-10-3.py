import sys
data = sys.stdin.read().split()
n, k = int(data[0]), int(data[1])
days = {}
total = {}
for i in range(n):
    name, d = data[2 + 2 * i], int(data[3 + 2 * i])
    if name not in days:
        days[name] = set()
        total[name] = 0
    days[name].add(d)
    total[name] += 1
good = 0
for name in days:
    cnt = len(days[name])
    print(name, cnt, total[name] - cnt)
    if cnt >= k:
        good += 1
print(good)
