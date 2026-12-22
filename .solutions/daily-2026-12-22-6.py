import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    pos = 2
    arr = [0] * n
    leave = [0] * n
    for i in range(n):
        a, w = int(data[pos]), int(data[pos + 1])
        pos += 2
        arr[i] = a
        leave[i] = a + w
    ans = [0] * n
    q = deque()
    nxt = 0
    served = 0
    for j in range(1, m + 1):
        b, c = int(data[pos]), int(data[pos + 1])
        pos += 2
        while nxt < n and arr[nxt] <= b:
            q.append(nxt)
            nxt += 1
        while c > 0 and q:
            i = q.popleft()
            if leave[i] < b:
                continue
            ans[i] = j
            c -= 1
            served += 1
    sys.stdout.write(f"{served}\n{' '.join(map(str, ans))}\n")


main()
