import sys
def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0]); q = int(data[1])
    slope = [0] * (n + 2)
    const = [0] * (n + 2)
    pos = 2
    for _ in range(q):
        l = int(data[pos]); r = int(data[pos + 1]); k = int(data[pos + 2]); pos += 3
        slope[l] += k; slope[r + 1] -= k
        c = k * (1 - l)
        const[l] += c; const[r + 1] -= c
    res = []
    a = b = 0
    best = None; bi = 0
    for i in range(1, n + 1):
        a += slope[i]; b += const[i]
        v = a * i + b
        res.append(v)
        if best is None or v > best:
            best = v; bi = i
    sys.stdout.write(' '.join(map(str, res)) + '\n' + f"{best} {bi}\n")
main()
