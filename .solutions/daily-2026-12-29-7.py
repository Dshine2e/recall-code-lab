import sys

data = sys.stdin.buffer.read().split()
s = data[0].decode()
p = data[1].decode()
q = int(data[2])
n, m = len(s), len(p)
# pre[i] = 1..i 번째 위치 가운데 패턴이 시작하는 곳의 수
pre = [0] * (n + 1)
for i in range(n):
    pre[i + 1] = pre[i] + (1 if s[i:i + m] == p else 0)
out = []
for k in range(q):
    l = int(data[3 + 2 * k])
    r = int(data[4 + 2 * k])
    last = r - m + 1
    if last < l:
        out.append(0)
    else:
        out.append(pre[last] - pre[l - 1])
sys.stdout.write("\n".join(map(str, out)) + "\n")
