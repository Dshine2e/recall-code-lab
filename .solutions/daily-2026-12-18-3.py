import sys

DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def to_dec(s, b):
    v = 0
    for c in s:
        v = v * b + DIGITS.index(c)
    return v


def to_base(v, b):
    if v == 0:
        return "0"
    out = []
    while v > 0:
        out.append(DIGITS[v % b])
        v //= b
    return "".join(reversed(out))


def main():
    data = sys.stdin.read().split()
    b = int(data[0])
    x, y = to_dec(data[1], b), to_dec(data[2], b)
    print(x)
    print(y)
    print(x + y)
    print(to_base(x + y, b))


main()
