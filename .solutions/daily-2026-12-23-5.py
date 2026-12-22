import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    h, w = int(data[0]), int(data[1])
    rows = [data[2 + i].decode() for i in range(h)]
    cmd = data[2 + h].decode()
    food = bytearray(h * w)
    wall = bytearray(h * w)
    start = 0
    for i, row in enumerate(rows):
        for j, ch in enumerate(row):
            if ch == '#':
                wall[i * w + j] = 1
            elif ch == '*':
                food[i * w + j] = 1
            elif ch == 'S':
                start = i * w + j
    occ = bytearray(h * w)
    body = deque([start])
    occ[start] = 1
    r, c = divmod(start, w)
    delta = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}
    length = 1
    crash = 0
    for t, ch in enumerate(cmd, 1):
        dr, dc = delta[ch]
        nr, nc = r + dr, c + dc
        if not (0 <= nr < h and 0 <= nc < w):
            crash = t
            break
        p = nr * w + nc
        if wall[p]:
            crash = t
            break
        if food[p]:
            food[p] = 0
            length += 1
        else:
            occ[body.popleft()] = 0
        if occ[p]:
            crash = t
            break
        occ[p] = 1
        body.append(p)
        r, c = nr, nc
    print(f"CRASH {crash}" if crash else "OK")
    print(length)


main()
