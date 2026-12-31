import sys


def main():
    m, a, b, x1, k = map(int, sys.stdin.read().split())
    first = [0] * m  # 값이 처음 나온 항 번호(0 이면 아직)
    seq = [0]        # seq[i] = i 번째 항 (1-based)
    x = x1
    i = 1
    while first[x] == 0:
        first[x] = i
        seq.append(x)
        x = (a * x + b) % m
        i += 1
    start = first[x]
    length = i - start
    if k < start:
        ans = seq[k]
    else:
        ans = seq[start + (k - start) % length]
    print(start, length)
    print(ans)


main()
