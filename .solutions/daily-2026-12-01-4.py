import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    s = set(map(int, data[1:1 + n]))
    best_len, best_start = 0, None
    for x in s:
        if x - 1 in s:
            continue
        y = x
        while y + 1 in s:
            y += 1
        ln = y - x + 1
        if ln > best_len or (ln == best_len and x < best_start):
            best_len, best_start = ln, x
    print(best_len, best_start)

main()
