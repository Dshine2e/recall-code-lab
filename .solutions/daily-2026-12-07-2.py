s = input().strip()
n = len(s)
for k in range(n):
    tail = s[k:]
    if tail == tail[::-1]:
        add = s[:k][::-1]
        print(k)
        print(s + add)
        break
