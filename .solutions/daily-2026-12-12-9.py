import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    size = 1
    while size < n:
        size *= 2
    tree = [-1] * (2 * size)
    for i in range(n):
        tree[size + i] = int(data[2 + i])
    for i in range(size - 1, 0, -1):
        a, b = tree[2 * i], tree[2 * i + 1]
        tree[i] = a if a > b else b
    idx = 2 + n
    out = []
    for _ in range(q):
        t = data[idx]
        if t == b"1":
            l, x = int(data[idx + 1]) - 1, int(data[idx + 2])
            idx += 3
            i = l + size
            found = True
            # l 칸부터 오른쪽으로, x 이상인 칸이 들어 있는 가장 왼쪽 덩어리까지 올라간다
            while tree[i] < x:
                while i & 1:
                    i >>= 1
                if i == 0:
                    found = False
                    break
                i += 1
            if not found:
                out.append("-1")
                continue
            while i < size:
                i *= 2
                if tree[i] < x:
                    i += 1
            out.append(str(i - size + 1))
            tree[i] -= x
        else:
            p, y = int(data[idx + 1]) - 1, int(data[idx + 2])
            idx += 3
            i = p + size
            tree[i] += y
        i >>= 1
        while i:
            a, b = tree[2 * i], tree[2 * i + 1]
            tree[i] = a if a > b else b
            i >>= 1
    sys.stdout.write("\n".join(out) + "\n")


main()
