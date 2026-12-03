import sys


def to_min(s):
    h, m = s.split(":")
    return int(h) * 60 + int(m)


lines = sys.stdin.read().split("\n")
n = int(lines[0])
total = 0
night = 0
for i in range(1, n + 1):
    a, b = lines[i].split()
    s, e = to_min(a), to_min(b)
    length = (e - s) % 1440
    total += length
    for t in range(s, s + length):
        m = t % 1440
        if m >= 22 * 60 or m < 6 * 60:
            night += 1
print(f"{total // 60}:{total % 60:02d}")
print(f"{night // 60}:{night % 60:02d}")
