import sys

data = sys.stdin.read().split()
n = int(data[0])
a = list(map(int, data[1:1 + n]))
best = max(a)
best_pos = a.index(best) + 1
best_cnt = a.count(best)
second = None
second_pos = -1
for i, x in enumerate(a):
    if x < best and (second is None or x > second):
        second, second_pos = x, i + 1
print(best, best_pos, best_cnt)
if second is None:
    print(-1)
else:
    print(second, second_pos)
