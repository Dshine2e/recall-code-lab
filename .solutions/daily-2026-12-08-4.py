import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    used = set()
    nxt = {}
    out = []
    for i in range(1, n + 1):
        s = data[i].decode()
        if s not in used:
            used.add(s)
            out.append(s)
            continue
        k = nxt.get(s, 1)
        while s + str(k) in used:
            k += 1
        name = s + str(k)
        nxt[s] = k + 1
        used.add(name)
        out.append(name)
    sys.stdout.write("\n".join(out) + "\n")

main()
