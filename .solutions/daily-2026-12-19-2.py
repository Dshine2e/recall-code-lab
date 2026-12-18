import sys


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    out = []
    best_steps, best_start = -1, 0
    for i in range(n):
        a = int(data[1 + i])
        x, steps, peak = a, 0, a
        while x != 1:
            if x % 2 == 0:
                x //= 2
            else:
                x = 3 * x + 1
            steps += 1
            if x > peak:
                peak = x
        out.append(f"{steps} {peak}")
        if steps > best_steps:
            best_steps, best_start = steps, a
    out.append(str(best_start))
    print("\n".join(out))


main()
