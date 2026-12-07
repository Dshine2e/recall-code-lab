import sys


def build(n, s, start_desc):
    # start_desc=False: 1..N 에서 '>' 덩어리를 뒤집음(가장 앞선 순열)
    # start_desc=True : N..1 에서 '<' 덩어리를 뒤집음(가장 뒤진 순열)
    if start_desc:
        res = list(range(n, 0, -1))
        flip = "<"
    else:
        res = list(range(1, n + 1))
        flip = ">"
    i = 0
    while i < n - 1:
        if s[i] == flip:
            j = i
            while j < n - 1 and s[j] == flip:
                j += 1
            res[i:j + 1] = res[i:j + 1][::-1]
            i = j
        else:
            i += 1
    return res


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    s = data[1]
    out = [" ".join(map(str, build(n, s, False))), " ".join(map(str, build(n, s, True)))]
    sys.stdout.write("\n".join(out) + "\n")


main()
