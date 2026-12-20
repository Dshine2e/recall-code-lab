import sys


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    masks, lens = [], []
    for name in data[1:1 + n]:
        m = 0
        ok = True
        for ch in name:
            b = 1 << (ord(ch) - 97)
            if m & b:
                ok = False
                break
            m |= b
        if ok:
            masks.append(m)
            lens.append(len(name))
    k = len(masks)
    best = [0, 1]  # 최대 글자 수, 그 방법 수

    def go(i, used, total):
        if i == k:
            if total > best[0]:
                best[0], best[1] = total, 1
            elif total == best[0]:
                best[1] += 1
            return
        if not (used & masks[i]):
            go(i + 1, used | masks[i], total + lens[i])
        go(i + 1, used, total)

    best = [-1, 0]
    go(0, 0, 0)
    print(best[0], best[1])


main()
