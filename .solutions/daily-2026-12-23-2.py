import sys
words = sys.stdin.readline().split()
print(" ".join(w[::-1] for w in words))
cnt = 0
best = ""
for w in words:
    low = w.lower()
    if low == low[::-1]:
        cnt += 1
        if len(w) > len(best):
            best = w
print(cnt)
print(best if cnt else "NONE")
