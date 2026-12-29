import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    items = []
    pos = 1
    for _ in range(n):
        inv = int(data[pos])
        urgent = int(data[pos + 1])
        zone = int(data[pos + 2])
        addr = int(data[pos + 3])
        pos += 4
        items.append((1 - urgent, zone, addr if zone % 2 == 1 else -addr, inv))
    items.sort()
    sys.stdout.write("\n".join(str(t[3]) for t in items) + "\n")


main()
