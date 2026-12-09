import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    h = [0] + [int(x) for x in data[2:2 + n]]
    up = [0] * (n + 1)    # up[i]: 1번에서 i번까지 정방향으로 걸을 때 오른 높이
    down = [0] * (n + 1)  # down[i]: 1번에서 i번까지 정방향으로 걸을 때 내려간 높이
    for i in range(2, n + 1):
        d = h[i] - h[i - 1]
        up[i] = up[i - 1] + (d if d > 0 else 0)
        down[i] = down[i - 1] + (-d if d < 0 else 0)
    out = []
    idx = 2 + n
    for _ in range(q):
        s, e = int(data[idx]), int(data[idx + 1])
        idx += 2
        if s <= e:
            out.append(f"{up[e] - up[s]} {down[e] - down[s]}")
        else:
            out.append(f"{down[s] - down[e]} {up[s] - up[e]}")
    sys.stdout.write("\n".join(out) + "\n")

main()
