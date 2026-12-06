SEG = [6, 2, 5, 5, 4, 5, 6, 3, 7, 6]


def count(x):
    if x == 0:
        return SEG[0]
    s = 0
    while x > 0:
        s += SEG[x % 10]
        x //= 10
    return s


def main():
    data = input().split()
    n = int(data[0]) if data else 0
    nums = list(map(int, input().split()))
    total = 0
    best_num, best = -1, -1
    for x in nums[:n]:
        c = count(x)
        total += c
        if c > best:
            best, best_num = c, x
    print(total)
    print(best_num, best)


main()
