import sys

s = sys.stdin.readline().rstrip("\n")
cnt = {}
order = []
for ch in s:
    if ch == " ":
        continue
    if ch not in cnt:
        cnt[ch] = 0
        order.append(ch)
    cnt[ch] += 1
once = "".join(c for c in order if cnt[c] == 1)
print(once if once else "NONE")
best = order[0]
for c in order:
    if cnt[c] > cnt[best]:
        best = c
print(best, cnt[best])
