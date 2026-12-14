import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    cells = set()
    total = 0
    out = []
    for i in range(n):
        x = int(data[1 + 2 * i])
        y = int(data[2 + 2 * i])
        if (x, y) not in cells:
            near = 0
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if (x + dx, y + dy) in cells:
                    near += 1
            total += 4 - 2 * near
            cells.add((x, y))
        out.append(total)
    sys.stdout.write("\n".join(map(str, out)) + "\n")
    print(len(cells))


main()
