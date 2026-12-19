import sys

data = sys.stdin.read().split()
n, c, s = int(data[0]), int(data[1]), int(data[2])
passed = []
cut = 0
pos = 3
for i in range(1, n + 1):
    a, b, d = int(data[pos]), int(data[pos + 1]), int(data[pos + 2])
    pos += 3
    if a < c or b < c or d < c:
        cut += 1
    elif a + b + d >= s:
        passed.append(i)
print(len(passed))
print(" ".join(map(str, passed)) if passed else "NONE")
print(cut)
