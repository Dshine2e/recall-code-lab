import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    s = set(map(int, data[1:1 + n]))
    best_len, best_start = 0, 0
    for x in s:
        if x - 1 in s:
            continue
        y = x
        while y + 1 in s:
            y += 1
        length = y - x + 1
        if length > best_len or (length == best_len and x < best_start):
            best_len, best_start = length, x
    print(best_len, best_start)


main()
