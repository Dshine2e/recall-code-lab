import sys

lines = sys.stdin.read().split()
n = int(lines[0])
vers = lines[1:1 + n]


def key(v):
    parts = [int(x) for x in v.split(".")]
    while len(parts) < 4:
        parts.append(0)
    return parts


order = sorted(vers, key=key)
distinct = len(set(tuple(key(v)) for v in vers))
print(distinct)
print("\n".join(order))
