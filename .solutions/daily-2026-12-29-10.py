import sys

data = sys.stdin.buffer.read().split()
n, q = int(data[0]), int(data[1])
size = n + q
tree = [0] * (size + 1)


def add(i, v):
    while i <= size:
        tree[i] += v
        i += i & -i


def prefix(i):
    s = 0
    while i > 0:
        s += tree[i]
        i -= i & -i
    return s


# 처음에는 책 i 를 q+i 칸에 두고, 앞쪽 1~q 칸은 빈자리로 남긴다
pos = [0] * (n + 1)
for i in range(1, n + 1):
    pos[i] = q + i
    tree[q + i] += 1
for i in range(1, size + 1):
    j = i + (i & -i)
    if j <= size:
        tree[j] += tree[i]
front = q
total = 0
out = []
idx = 2
for _ in range(q):
    t = data[idx]
    x = int(data[idx + 1])
    idx += 2
    if t == b"1":
        p = pos[x]
        total += prefix(p) - 1
        add(p, -1)
        pos[x] = front
        add(front, 1)
        front -= 1
    else:
        out.append(prefix(pos[x]))
out.append(total)
sys.stdout.write("\n".join(map(str, out)) + "\n")
