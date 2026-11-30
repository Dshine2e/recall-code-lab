import sys
def main():
    data = list(map(int, sys.stdin.read().split()))
    n, s = data[0], data[1]
    a = sorted(data[2:2 + n])
    count = 0
    first = None
    pick = []
    def go(start, remain):
        nonlocal count, first
        if remain == 0:
            count += 1
            if first is None:
                first = pick[:]
            return
        for i in range(start, n):
            if a[i] > remain:
                break
            if i > start and a[i] == a[i - 1]:
                continue
            pick.append(a[i])
            go(i + 1, remain - a[i])
            pick.pop()
    go(0, s)
    print(count)
    if first is not None:
        print(" ".join(map(str, first)))
main()
