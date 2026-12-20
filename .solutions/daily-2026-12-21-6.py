import sys


def main():
    data = sys.stdin.read().split()
    r, c = int(data[0]), int(data[1])
    g = data[2:2 + r]
    seen = [[False] * c for _ in range(r)]
    shapes = {}
    pieces = 0
    for si in range(r):
        for sj in range(c):
            if g[si][sj] != "#" or seen[si][sj]:
                continue
            pieces += 1
            seen[si][sj] = True
            todo = [(si, sj)]
            cells = []
            while todo:
                i, j = todo.pop()
                cells.append((i, j))
                for ni, nj in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
                    if 0 <= ni < r and 0 <= nj < c and not seen[ni][nj] and g[ni][nj] == "#":
                        seen[ni][nj] = True
                        todo.append((ni, nj))
            top = min(i for i, _ in cells)
            left = min(j for _, j in cells)
            key = tuple(sorted((i - top, j - left) for i, j in cells))
            shapes[key] = shapes.get(key, 0) + 1
    print(pieces, len(shapes), max(shapes.values(), default=0))


main()
