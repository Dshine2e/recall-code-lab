import sys


def main():
    data = sys.stdin.buffer.read().split()
    m, l = int(data[0]), int(data[1])
    groups = {}  # 꼴 -> [학생 수, 가장 작은 번호]
    pos = 2
    for s in range(1, m + 1):
        row = list(map(int, data[pos:pos + l]))
        pos += l
        order = {v: k for k, v in enumerate(sorted(set(row)))}
        key = tuple(order[v] for v in row)
        g = groups.get(key)
        if g is None:
            groups[key] = [1, s]
        else:
            g[0] += 1
    best_size, best_id = 0, 0
    for size, first in groups.values():
        if size > best_size or (size == best_size and first < best_id):
            best_size, best_id = size, first
    print(len(groups))
    print(best_size, best_id)


main()
