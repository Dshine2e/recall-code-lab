import sys


def main():
    data = sys.stdin.read().split()
    m, q = int(data[0]), int(data[1])
    pos = 2
    blocks = []  # [시작, 크기, 이름] 을 시작 주소 순서로
    used = {}
    out = []

    def compact():
        moved = 0
        cur = 0
        for b in blocks:
            if b[0] != cur:
                moved += 1
                b[0] = cur
            cur += b[1]
        return moved

    for _ in range(q):
        cmd = data[pos]
        pos += 1
        if cmd == "ALLOC":
            name, s = data[pos], int(data[pos + 1])
            pos += 2
            if name in used:
                out.append("ERROR")
                continue
            prev_end = 0
            place = -1
            idx = len(blocks)
            for i, b in enumerate(blocks):
                if b[0] - prev_end >= s:
                    place, idx = prev_end, i
                    break
                prev_end = b[0] + b[1]
            if place < 0 and m - prev_end >= s:
                place, idx = prev_end, len(blocks)
            if place < 0:
                total_used = sum(b[1] for b in blocks)
                if m - total_used >= s:
                    compact()
                    place, idx = total_used, len(blocks)
            if place < 0:
                out.append("-1")
                continue
            blocks.insert(idx, [place, s, name])
            used[name] = s
            out.append(str(place))
        elif cmd == "FREE":
            name = data[pos]
            pos += 1
            if name not in used:
                out.append("ERROR")
                continue
            for i, b in enumerate(blocks):
                if b[2] == name:
                    del blocks[i]
                    break
            out.append(str(used.pop(name)))
        elif cmd == "COMPACT":
            out.append(str(compact()))
        else:  # QUERY
            gaps = 0
            big = 0
            prev_end = 0
            for b in blocks:
                if b[0] > prev_end:
                    gaps += 1
                    big = max(big, b[0] - prev_end)
                prev_end = b[0] + b[1]
            if m > prev_end:
                gaps += 1
                big = max(big, m - prev_end)
            out.append(f"{gaps} {big}")
    print("\n".join(out))


main()
