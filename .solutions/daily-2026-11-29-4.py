import sys

def key(name):
    parts = []
    i = 0
    n = len(name)
    while i < n:
        j = i
        dig = name[i].isdigit()
        while j < n and name[j].isdigit() == dig:
            j += 1
        chunk = name[i:j]
        if dig:
            v = chunk.lstrip("0")
            parts.append((0, len(v), v))
        else:
            parts.append((1, chunk))
        i = j
    return (tuple(parts), name)

data = sys.stdin.read().split()
n = int(data[0])
names = data[1:1 + n]
names.sort(key=key)
sys.stdout.write("\n".join(names) + "\n")
