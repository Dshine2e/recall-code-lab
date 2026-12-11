import sys


def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    # 바깥에 물 한 겹을 둘러 경계 검사를 없앤다
    W = m + 2
    land = bytearray((n + 2) * W)
    for i in range(n):
        row = data[2 + i]
        base = (i + 1) * W + 1
        for j, ch in enumerate(row):
            if ch == "#":
                land[base + j] = 1
    seen = bytearray(len(land))
    count = 0
    best_area = best_per = 0
    for s in range(len(land)):
        if not land[s] or seen[s]:
            continue
        count += 1
        seen[s] = 1
        stack = [s]
        area = per = 0
        while stack:
            cur = stack.pop()
            area += 1
            for nx in (cur - W, cur + W, cur - 1, cur + 1):
                if land[nx]:
                    if not seen[nx]:
                        seen[nx] = 1
                        stack.append(nx)
                else:
                    per += 1
        if area > best_area or (area == best_area and per > best_per):
            best_area, best_per = area, per
    print(count, best_area, best_per)


main()
