import sys
from bisect import bisect_right


def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    segs = sorted((int(data[2 + 2 * i]), int(data[3 + 2 * i])) for i in range(n))
    blocks = []
    for l, r in segs:
        if blocks and l <= blocks[-1][1]:
            if r > blocks[-1][1]:
                blocks[-1][1] = r
        else:
            blocks.append([l, r])
    starts = [b[0] for b in blocks]
    total = sum(r - l for l, r in blocks)
    out = [f"{len(blocks)} {total}"]
    pos = 2 + 2 * n
    for _ in range(q):
        x = int(data[pos])
        pos += 1
        k = bisect_right(starts, x) - 1  # 시작이 x 이하인 마지막 덩어리
        if k >= 0 and x <= blocks[k][1]:
            out.append(f"IN {blocks[k][0]} {blocks[k][1]}")
            continue
        best = None
        if k >= 0:
            best = x - blocks[k][1]
        if k + 1 < len(blocks):
            d = blocks[k + 1][0] - x
            best = d if best is None else min(best, d)
        out.append(f"OUT {best}")
    sys.stdout.write("\n".join(out) + "\n")


main()
