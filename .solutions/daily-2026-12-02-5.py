import sys

def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    owner = {}
    cnt = {}
    out = []
    i = 1
    for _ in range(q):
        cmd = data[i]
        if cmd == b"SET":
            k, v = int(data[i + 1]), data[i + 2].decode()
            i += 3
            old = owner.get(k)
            if old is not None:
                cnt[old] -= 1
            owner[k] = v
            cnt[v] = cnt.get(v, 0) + 1
        elif cmd == b"DEL":
            k = int(data[i + 1])
            i += 2
            old = owner.pop(k, None)
            if old is not None:
                cnt[old] -= 1
        elif cmd == b"GET":
            k = int(data[i + 1])
            i += 2
            out.append(owner.get(k, "EMPTY"))
        else:
            v = data[i + 1].decode()
            i += 2
            out.append(str(cnt.get(v, 0)))
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))

main()
