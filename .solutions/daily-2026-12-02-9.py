import sys

def main():
    lines = sys.stdin.read().split("\n")
    r, c, p = map(int, lines[0].split())
    g = [list(lines[1 + i].strip()) for i in range(r)]
    cmd = lines[1 + r].strip()
    for i in range(r):
        for j in range(c):
            if g[i][j] == "R":
                ri, rj = i, j
                g[i][j] = "."
    delta = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
    moved = filled = 0
    pos = 0
    while pos < len(cmd):
        d = cmd[pos]
        pos += 1
        start = pos
        while pos < len(cmd) and cmd[pos].isdigit():
            pos += 1
        times = int(cmd[start:pos]) if pos > start else 1
        di, dj = delta[d]
        for _ in range(times):
            ni, nj = ri + di, rj + dj
            cell = g[ni][nj]
            if cell == "#" or cell == "O":
                continue
            if cell == ".":
                ri, rj = ni, nj
                moved += 1
                continue
            k = 0
            ei, ej = ni, nj
            while g[ei][ej] == "B":
                k += 1
                ei, ej = ei + di, ej + dj
            end = g[ei][ej]
            if k > p or end == "#":
                continue
            if end == ".":
                g[ei][ej] = "B"
            else:
                g[ei][ej] = "."
                filled += 1
            g[ni][nj] = "."
            ri, rj = ni, nj
            moved += 1
    g[ri][rj] = "R"
    out = ["".join(row) for row in g]
    out.append(f"{moved} {filled}")
    print("\n".join(out))

main()
