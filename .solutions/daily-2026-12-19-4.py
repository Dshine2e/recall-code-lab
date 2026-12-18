import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, length, t = int(data[0]), int(data[1]), int(data[2])
    pos = [0] * n
    ghosts = [0] * n
    for i in range(n):
        p = int(data[3 + 2 * i])
        d = data[4 + 2 * i]
        pos[i] = p
        ghosts[i] = p + t if d == b'R' else p - t
    order = sorted(range(n), key=lambda i: pos[i])
    ghosts.sort()
    left = 0
    while left < n and ghosts[left] <= 0:
        left += 1
    right = 0
    while right < n - left and ghosts[n - 1 - right] >= length:
        right += 1
    ans = ["OUT"] * n
    for k in range(left, n - right):
        ans[order[k]] = str(ghosts[k])
    out = [str(n - left - right)]
    out.extend(ans)
    sys.stdout.write("\n".join(out) + "\n")


main()
