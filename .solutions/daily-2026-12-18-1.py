import sys


def convert(s):
    lower_only = all(c.islower() or c == '_' for c in s)
    if lower_only and '_' in s:
        if s[0] == '_' or s[-1] == '_' or '__' in s:
            return "ERROR"
        out = []
        up = False
        for c in s:
            if c == '_':
                up = True
            else:
                out.append(c.upper() if up else c)
                up = False
        return "".join(out)
    if lower_only:
        return s
    if '_' in s or not s[0].islower():
        return "ERROR"
    out = []
    for c in s:
        if c.isupper():
            out.append('_')
            out.append(c.lower())
        else:
            out.append(c)
    return "".join(out)


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    print("\n".join(convert(s) for s in data[1:1 + n]))


main()
