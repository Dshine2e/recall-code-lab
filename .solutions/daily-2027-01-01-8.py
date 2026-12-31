import sys

data = sys.stdin.read().split()
n, k = int(data[0]), int(data[1])
s = data[2]
ends = [0] * (n + 1)
active = 0
ops = 0
for i in range(n):
    active ^= ends[i]
    state = (s[i] == "1") ^ (active & 1)
    if not state:
        if i + k > n:
            print(-1)
            sys.exit()
        ops += 1
        active ^= 1
        ends[i + k] ^= 1
print(ops)
