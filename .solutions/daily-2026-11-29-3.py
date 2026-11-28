s = input().strip()
k = int(input())
for _ in range(k - 1):
    parts = []
    i = 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        parts.append(str(j - i))
        parts.append(s[i])
        i = j
    s = "".join(parts)
print(s)
