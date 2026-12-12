import sys


def main():
    s, n = map(int, sys.stdin.read().split())
    pos = s
    visited = {s}
    right = 0
    again = 0
    highest = s
    for k in range(1, n + 1):
        if pos - k >= 0 and (pos - k) not in visited:
            pos -= k
        else:
            pos += k
            right += 1
            if pos in visited:
                again += 1
        visited.add(pos)
        highest = max(highest, pos)
    print(pos)
    print(right, again)
    print(highest)


main()
