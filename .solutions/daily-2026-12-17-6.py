import sys
from collections import deque
def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    t = [0] * n
    fast = [False] * n
    for i in range(n):
        t[i] = int(data[2 + 2 * i])
        fast[i] = data[3 + 2 * i] == b'F'
    ans = [0] * n
    fq, gq = deque(), deque()
    i = 0
    now = 0
    streak = 0
    done = 0
    while done < n:
        if not fq and not gq and now < t[i]:
            now = t[i]
        while i < n and t[i] <= now:
            (fq if fast[i] else gq).append(i)
            i += 1
        if fq and (streak < k or not gq):
            ans[fq.popleft()] = now
            streak += 1
        else:
            ans[gq.popleft()] = now
            streak = 0
        done += 1
        now += 1
    sys.stdout.write("\n".join(map(str, ans)) + "\n")
main()
