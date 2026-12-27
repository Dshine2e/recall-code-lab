import sys

def main():
    data = sys.stdin.read().split()
    k, h, m = int(data[0]), int(data[1]), int(data[2])
    hs = [int(x) for x in data[3:3 + k]]
    pos = 3 + k
    fail = 0
    first_full = 0
    for i in range(1, m + 1):
        a = int(data[pos]) - 1
        b = int(data[pos + 1]) - 1
        pos += 2
        if hs[a] == 0 or hs[b] == h:
            fail += 1
            continue
        hs[a] -= 1
        hs[b] += 1
        if hs[b] == h and first_full == 0:
            first_full = i
    print(fail)
    print(" ".join(map(str, hs)))
    print(first_full)

main()
