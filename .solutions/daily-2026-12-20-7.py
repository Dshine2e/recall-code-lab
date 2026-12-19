import sys


def main():
    data = sys.stdin.read().split()
    s, p = data[0], data[1]
    n, m = len(s), len(p)
    if m > n:
        print(0)
        return
    need = [0] * 26
    for ch in p:
        need[ord(ch) - 97] += 1
    have = [0] * 26
    # ok = 개수가 맞는 글자 종류 수
    ok = sum(1 for c in range(26) if need[c] == 0)
    sb = [ord(ch) - 97 for ch in s]

    def add(c, d):
        nonlocal ok
        if have[c] == need[c]:
            ok -= 1
        have[c] += d
        if have[c] == need[c]:
            ok += 1

    found = []
    for i in range(n):
        add(sb[i], 1)
        if i >= m:
            add(sb[i - m], -1)
        if i >= m - 1 and ok == 26:
            found.append(i - m + 2)
    print(len(found))
    if found:
        print(found[0], found[-1])


main()
