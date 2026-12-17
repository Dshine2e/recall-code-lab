import sys
def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    qs = list(map(int, data[1:1 + q]))
    m = max(qs)
    phi = list(range(m + 1))
    for p in range(2, m + 1):
        if phi[p] == p:
            for x in range(p, m + 1, p):
                phi[x] -= phi[x] // p
    acc = [0] * (m + 1)
    s = 1
    for i in range(1, m + 1):
        s += phi[i]
        acc[i] = s
    sys.stdout.write("\n".join(str(acc[n]) for n in qs) + "\n")
main()
