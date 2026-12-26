import sys
from bisect import bisect_left
data = sys.stdin.buffer.read().split()
n = int(data[0])
a = list(map(int, data[1:1 + n]))
# start[i]: i 번 도자기로 시작하는 가장 긴 엄격 증가 길이 (뒤에서부터, 값에 - 를 붙여 증가로)
start = [0] * n
tails = []
for i in range(n - 1, -1, -1):
    c = -a[i]
    k = bisect_left(tails, c)
    if k == len(tails):
        tails.append(c)
    else:
        tails[k] = c
    start[i] = k + 1
L = len(tails)
res = []
need = L
last = 0
for i in range(n):
    if need > 0 and start[i] == need and a[i] > last:
        res.append(i + 1)
        last = a[i]
        need -= 1
print(L)
print(' '.join(map(str, res)))
