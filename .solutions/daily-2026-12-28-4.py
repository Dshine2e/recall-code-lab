import sys

LOWER = set("abcdefghijklmnopqrstuvwxyz")
PATHCH = LOWER | {"/"}
DIGITS = set("0123456789")


def parse(line):
    if "?" in line:
        path, query = line.split("?", 1)
    else:
        path, query = line, None
    if not path or path[0] != "/" or any(c not in PATHCH for c in path):
        return None
    qty = 1
    if query is not None:
        for piece in query.split("&"):
            if piece.count("=") != 1:
                return None
            name, value = piece.split("=")
            if not name or any(c not in LOWER for c in name):
                return None
            if not (1 <= len(value) <= 9) or any(c not in DIGITS for c in value):
                return None
            if name == "qty":
                qty = int(value)
    return path, qty


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    bad = 0
    cnt = {}
    tot = {}
    for line in data[1:1 + n]:
        r = parse(line)
        if r is None:
            bad += 1
            continue
        p, q = r
        cnt[p] = cnt.get(p, 0) + 1
        tot[p] = tot.get(p, 0) + q
    out = [str(bad)]
    for p in sorted(cnt):
        out.append(f"{p} {cnt[p]} {tot[p]}")
    print("\n".join(out))

main()
