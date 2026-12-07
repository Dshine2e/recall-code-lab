import sys


def main():
    data = sys.stdin.read().split()
    h, w = int(data[0]), int(data[1])
    grid = data[2:2 + h]
    cmds = data[2 + h]
    r = c = 0
    for i in range(h):
        j = grid[i].find("S")
        if j >= 0:
            r, c = i, j
    dr = [-1, 0, 1, 0]
    dc = [0, 1, 0, -1]
    d = 0
    bumps = 0
    seen = [[False] * w for _ in range(h)]
    seen[r][c] = True
    visited = 1
    for ch in cmds:
        if ch == "L":
            d = (d + 3) % 4
        elif ch == "R":
            d = (d + 1) % 4
        else:
            k = d if ch == "F" else (d + 2) % 4
            nr, nc = r + dr[k], c + dc[k]
            if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] != "#":
                r, c = nr, nc
                if not seen[r][c]:
                    seen[r][c] = True
                    visited += 1
            else:
                bumps += 1
    print(r + 1, c + 1, "NESW"[d])
    print(bumps, visited)


main()
