import re
import sys

PAT = re.compile(r"(?:(0|[1-9][0-9]*)d)?(?:(0|[1-9][0-9]*)h)?(?:(0|[1-9][0-9]*)m)?(?:(0|[1-9][0-9]*)s)?")
MUL = (86400, 3600, 60, 1)
LIMIT = 1_000_000


def parse(dur):
    m = PAT.fullmatch(dur)
    if not m or not dur:
        return None
    total = 0
    for g, mul in zip(m.groups(), MUL):
        if g is None:
            continue
        if len(g) > 7 or int(g) > LIMIT:
            return None
        total += int(g) * mul
    return total


def fmt(t):
    if t == 0:
        return "0s"
    parts = []
    for mul, u in zip(MUL, "dhms"):
        q, t = divmod(t, mul)
        if q:
            parts.append(f"{q}{u}")
    return "".join(parts)


def main():
    data = sys.stdin.buffer.read().decode().split()
    n = int(data[0])
    bad = 0
    tot = {}
    for i in range(n):
        name, dur = data[1 + 2 * i], data[2 + 2 * i]
        v = parse(dur)
        if v is None:
            bad += 1
        else:
            tot[name] = tot.get(name, 0) + v
    out = [str(bad)]
    for name, t in sorted(tot.items(), key=lambda x: (-x[1], x[0])):
        out.append(f"{name} {fmt(t)}")
    sys.stdout.write("\n".join(out) + "\n")


main()
