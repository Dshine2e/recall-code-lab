import sys
def sums_mod(arr, m):
    s = [0]
    for x in arr:
        x %= m
        s = s + [(v + x) % m for v in s]
    return s
def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0]); m = int(data[1])
    a = list(map(int, data[2:2 + n]))
    half = n // 2
    A = sums_mod(a[:half], m)
    B = sums_mod(a[half:], m)
    A.sort()
    B.sort()
    best = -1
    j = len(B) - 1
    for x in A:
        lim = m - 1 - x
        while B[j] > lim:
            j -= 1
        if x + B[j] > best:
            best = x + B[j]
    cnt = {}
    for y in B:
        cnt[y] = cnt.get(y, 0) + 1
    ways = 0
    for x in A:
        ways += cnt.get((best - x) % m, 0)
    if best == 0:
        ways -= 1
    print(best)
    print(ways)
main()
