import sys
data = sys.stdin.read().split()
t = int(data[0])
res = []
for k in range(1, t + 1):
    s = list(data[k])
    n = len(s)
    c = 0
    for i in range(n // 2):
        j = n - 1 - i
        if s[i] != s[j]:
            c += 1
            m = min(s[i], s[j])
            s[i] = s[j] = m
    res.append(f"{c} {''.join(s)}")
print("\n".join(res))
