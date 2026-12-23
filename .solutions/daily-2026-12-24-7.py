import sys
def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1 + n]))
    total = sum(a)
    if total % 3 != 0:
        print(0); print(-1); return
    third = total // 3
    cnt_first = 0
    first_pos = -1
    ways = 0
    best = None
    s = 0
    # j 는 두 번째 자르는 자리(1 ≤ j ≤ n-1), 첫 자리는 i < j
    for j in range(1, n):
        s += a[j - 1]
        if s == 2 * third and cnt_first > 0:
            ways += cnt_first
            if best is None:
                best = (first_pos, j)
        if s == third:
            cnt_first += 1
            if first_pos == -1:
                first_pos = j
    print(ways)
    print(-1 if best is None else f"{best[0]} {best[1]}")
main()
