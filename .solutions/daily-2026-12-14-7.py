import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    cnt = {0: 1}
    first = {0: 0}
    total = 0
    cur = 0
    best_len, best_start = 0, 0
    for i in range(1, n + 1):
        cur = (cur + int(data[1 + i])) % m
        c = cnt.get(cur, 0)
        total += c
        cnt[cur] = c + 1
        if c == 0:
            first[cur] = i
        else:
            length = i - first[cur]
            if length > best_len:
                best_len, best_start = length, first[cur] + 1
    if total == 0:
        print(0)
    else:
        print(total)
        print(best_len, best_start)


main()
