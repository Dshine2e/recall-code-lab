import sys


def main():
    data = sys.stdin.read().split()
    r, c = int(data[0]), int(data[1])
    g = "".join(data[2:2 + r])
    n = r * c
    seen = bytearray(n)
    islands = lakes = biggest = 0
    for s in range(n):
        if seen[s]:
            continue
        kind = g[s]
        seen[s] = 1
        todo = [s]
        size = 0
        border = False
        while todo:
            v = todo.pop()
            size += 1
            i, j = divmod(v, c)
            if i == 0 or j == 0 or i == r - 1 or j == c - 1:
                border = True
            if i > 0 and not seen[v - c] and g[v - c] == kind:
                seen[v - c] = 1
                todo.append(v - c)
            if i < r - 1 and not seen[v + c] and g[v + c] == kind:
                seen[v + c] = 1
                todo.append(v + c)
            if j > 0 and not seen[v - 1] and g[v - 1] == kind:
                seen[v - 1] = 1
                todo.append(v - 1)
            if j < c - 1 and not seen[v + 1] and g[v + 1] == kind:
                seen[v + 1] = 1
                todo.append(v + 1)
        if kind == '#':
            islands += 1
        elif not border:
            lakes += 1
            biggest = max(biggest, size)
    print(islands, lakes, biggest)


main()
