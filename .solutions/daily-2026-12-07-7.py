import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    ev = []
    for i in range(n):
        l, r = int(data[1 + 2 * i]), int(data[2 + 2 * i])
        ev.append((l, i + 1))
        ev.append((r, -(i + 1)))
    ev.sort()
    ans = [0] * (n + 1)
    cnt = 0
    idsum = 0
    prev = 0
    for x, e in ev:
        if cnt == 1:
            ans[idsum] += x - prev
        if e > 0:
            cnt += 1
            idsum += e
        else:
            cnt -= 1
            idsum += e
        prev = x
    sys.stdout.write("\n".join(map(str, ans[1:])) + "\n")


main()
