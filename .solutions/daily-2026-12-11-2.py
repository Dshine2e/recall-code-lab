import sys

SMALL = {"a", "an", "the", "and", "or", "of", "in", "on", "at", "to"}


def main():
    words = sys.stdin.readline().split()
    out = []
    n = len(words)
    for i, w in enumerate(words):
        low = w.lower()
        if 0 < i < n - 1 and low in SMALL:
            out.append(low)
        else:
            out.append(low[0].upper() + low[1:])
    print(" ".join(out))


main()
