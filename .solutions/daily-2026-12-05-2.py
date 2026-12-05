n, s = map(int, input().split())
a = list(map(int, input().split()))
cnt = 0
longest = 0
for i in range(n):
    total = 0
    for j in range(i, n):
        total += a[j]
        if total == s:
            cnt += 1
            longest = max(longest, j - i + 1)
print(cnt, longest)
