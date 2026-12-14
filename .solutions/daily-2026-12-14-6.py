import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    s = data[2].decode()
    diff = [0] * (n + 2)
    pos = 3
    for _ in range(m):
        l, r = int(data[pos]), int(data[pos + 1])
        pos += 2
        diff[l] += 1
        diff[r + 1] -= 1
    cur = 0
    res = []
    best_len, best_start = 0, 0
    run = 0
    for i in range(1, n + 1):
        cur += diff[i]
        on = (s[i - 1] == '1') ^ (cur % 2 == 1)
        res.append('1' if on else '0')
        if on:
            run += 1
            if run > best_len:
                best_len, best_start = run, i - run + 1
        else:
            run = 0
    print("".join(res))
    print(res.count('1'))
    print(best_len, best_start)


main()
