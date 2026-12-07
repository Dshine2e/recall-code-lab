import sys


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    out = []
    idx = 1
    for _ in range(n):
        a1, b1, a2, b2 = map(int, data[idx:idx + 4])
        idx += 4
        if a1 == a2 and b1 == b2:
            out.append("SAME")
        elif a1 <= a2 and b2 <= b1:
            out.append("FIRST")
        elif a2 <= a1 and b1 <= b2:
            out.append("SECOND")
        elif max(a1, a2) < min(b1, b2):
            out.append("OVERLAP")
        elif max(a1, a2) == min(b1, b2):
            out.append("TOUCH")
        else:
            out.append("APART")
    print("\n".join(out))


main()
