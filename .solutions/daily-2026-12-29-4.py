import sys

data = sys.stdin.buffer.read().split()
q = int(data[0])
qs = [int(x) for x in data[1:1 + q]]
LIM = max(qs) + 1
spf = list(range(LIM))
i = 2
while i * i < LIM:
    if spf[i] == i:
        for j in range(i * i, LIM, i):
            if spf[j] == j:
                spf[j] = i
    i += 1
out = []
for n in qs:
    d = 1
    while n > 1:
        p = spf[n]
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        d *= 2 * e + 1
    out.append((d + 1) // 2)
sys.stdout.write("\n".join(map(str, out)) + "\n")
