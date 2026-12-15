import sys
from bisect import bisect_left

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    segs = []
    xs, ys = set(), set()
    for i in range(n):
        x1, y1, x2, y2 = map(int, data[1 + 4 * i: 5 + 4 * i])
        segs.append((x1, y1, x2, y2))
        xs.update((x1, x2)); ys.update((y1, y2))
    xs = sorted(xs); ys = sorted(ys)
    # 좌표 i 번째 값 -> 칸 2*i+1, 사이 띠 -> 짝수 칸, 바깥 여백 포함
    W = 2 * len(xs) + 1
    H = 2 * len(ys) + 1
    wall = bytearray(W * H)
    for x1, y1, x2, y2 in segs:
        a = 2 * bisect_left(xs, min(x1, x2)) + 1
        b = 2 * bisect_left(xs, max(x1, x2)) + 1
        c = 2 * bisect_left(ys, min(y1, y2)) + 1
        d = 2 * bisect_left(ys, max(y1, y2)) + 1
        for gx in range(a, b + 1):
            for gy in range(c, d + 1):
                wall[gy * W + gx] = 1
    seen = wall  # 벽 칸과 방문한 칸을 같은 배열에 표시
    closed = 0
    for start in range(W * H):
        if seen[start]:
            continue
        seen[start] = 1
        stack = [start]
        touches = False
        while stack:
            v = stack.pop()
            gy, gx = divmod(v, W)
            if gx == 0 or gy == 0 or gx == W - 1 or gy == H - 1:
                touches = True
            if gx > 0 and not seen[v - 1]:
                seen[v - 1] = 1; stack.append(v - 1)
            if gx < W - 1 and not seen[v + 1]:
                seen[v + 1] = 1; stack.append(v + 1)
            if gy > 0 and not seen[v - W]:
                seen[v - W] = 1; stack.append(v - W)
            if gy < H - 1 and not seen[v + W]:
                seen[v + W] = 1; stack.append(v + W)
        if not touches:
            closed += 1
    print(closed)

main()
