import sys

data = sys.stdin.buffer.read().split()
m = int(data[0])
sent = set()
for i in range(m):
    a, b = int(data[1 + 2 * i]), int(data[2 + 2 * i])
    sent.add((a, b))
mutual = 0
oneway = 0
for a, b in sent:
    if (b, a) in sent:
        mutual += 1
    else:
        oneway += 1
print(mutual // 2)
print(oneway)
