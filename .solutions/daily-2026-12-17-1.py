L, P, A = map(int, input().split())
cnt = 0
best = None
for w in range(1, L + 1):
    for h in range(1, L + 1):
        if 2 * (w + h) <= P and w * h >= A:
            cnt += 1
            if best is None or w * h > best[0] * best[1]:
                best = (w, h)
print(cnt)
print(-1 if best is None else f"{best[0]} {best[1]}")
