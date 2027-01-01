n = int(input())
a = list(map(int, input().split()))
first = 0
for i in range(1, n):
    if a[i] > a[first]:
        first = i
second = -1
for i in range(n):
    if i != first and a[i] > second:
        second = a[i]
res = []
for i in range(n):
    res.append(second if i == first else a[first])
print(' '.join(map(str, res)))
print(first + 1, a.count(a[first]))
