import sys
from collections import deque


def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    grid = "".join(data[2:2 + n])
    cells = n * m
    # 칸 종류: -1 벽, 0 빈칸, 1~3 스위치(켜면 바뀌는 비트), 이 밖에는 문(필요한 비트)
    switch = [0] * cells
    door = [0] * cells
    wall = bytearray(cells)
    for i, ch in enumerate(grid):
        if ch == "#":
            wall[i] = 1
        elif ch in "abc":
            switch[i] = 1 << (ord(ch) - 97)
        elif ch in "ABC":
            door[i] = 1 << (ord(ch) - 65)
    start = grid.index("S")
    goal = grid.index("E")
    # 상태 번호 = 칸 * 8 + 켜진 스위치 색 묶음
    dist = [-1] * (cells * 8)
    dist[start * 8] = 0
    q = deque([start * 8])
    while q:
        st = q.popleft()
        cur, mask = divmod(st, 8)
        if cur == goal:
            print(dist[st])
            return
        r, c = divmod(cur, m)
        nd = dist[st] + 1
        for ok, nx in ((r > 0, cur - m), (r < n - 1, cur + m), (c > 0, cur - 1), (c < m - 1, cur + 1)):
            if not ok or wall[nx]:
                continue
            if door[nx] and not (mask & door[nx]):
                continue
            ns = nx * 8 + (mask ^ switch[nx])
            if dist[ns] < 0:
                dist[ns] = nd
                q.append(ns)
    print(-1)


main()
