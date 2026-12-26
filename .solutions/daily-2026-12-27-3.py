n = int(input())
p = list(map(int, input().split()))
lo = 0
hi = 0
gain = None
drop = None
for j in range(1, n):
    if p[j] - p[lo] > 0 and (gain is None or p[j] - p[lo] > gain[0]):
        gain = (p[j] - p[lo], lo + 1, j + 1)
    if p[hi] - p[j] > 0 and (drop is None or p[hi] - p[j] > drop[0]):
        drop = (p[hi] - p[j], hi + 1, j + 1)
    if p[j] < p[lo]:
        lo = j
    if p[j] > p[hi]:
        hi = j
for r in (gain, drop):
    print("NONE" if r is None else "%d %d %d" % r)
