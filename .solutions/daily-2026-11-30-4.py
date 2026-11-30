import sys
def main():
    data = sys.stdin.buffer.read().split()
    r, c, q = int(data[0]), int(data[1]), int(data[2])
    grid = [0] * (r * c)
    pos = [0] * (r * c + 1)
    dr = (0, 1, 0, -1)
    dc = (1, 0, -1, 0)
    y = x = 0
    d = 0
    for k in range(1, r * c + 1):
        idx = y * c + x
        grid[idx] = k
        pos[k] = idx
        ny, nx = y + dr[d], x + dc[d]
        if not (0 <= ny < r and 0 <= nx < c) or grid[ny * c + nx]:
            d = (d + 1) & 3
            ny, nx = y + dr[d], x + dc[d]
        y, x = ny, nx
    out = []
    i = 3
    for _ in range(q):
        if data[i] == b"1":
            p = pos[int(data[i + 1])]
            out.append(f"{p // c + 1} {p % c + 1}")
            i += 2
        else:
            out.append(str(grid[(int(data[i + 1]) - 1) * c + int(data[i + 2]) - 1]))
            i += 3
    sys.stdout.write("\n".join(out) + "\n")
main()
