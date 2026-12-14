import sys


def main():
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    msgs = data[2:2 + n]
    passed, blocked = [], []
    for i in range(n):
        start = max(0, i - k)
        if msgs[i] in msgs[start:i]:
            blocked.append(i + 1)
        else:
            passed.append(msgs[i])
    print(len(passed))
    for m in passed:
        print(m)
    print(" ".join(map(str, blocked)) if blocked else 0)


main()
