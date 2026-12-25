import sys
data = sys.stdin.read().split()
n, d = int(data[0]), int(data[1])
a = list(map(int, data[2:2 + n]))
kept = []
broken = 0
spike = 0
last = None
for x in a:
    if x == -1:
        broken += 1
    elif last is not None and abs(x - last) > d:
        spike += 1
    else:
        kept.append(x)
        last = x
print(len(kept))
print(" ".join(map(str, kept)) if kept else "EMPTY")
print(broken, spike)
