import sys


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    names = data[1:1 + n]
    count = {}
    first = {}
    order = []
    out = []
    for name in names:
        key = name.lower()
        if key not in count:
            count[key] = 0
            first[key] = name
            order.append(key)
        count[key] += 1
        if count[key] == 1:
            out.append(name)
        else:
            out.append(f"{name}({count[key]})")
    best = order[0]
    for key in order:
        if count[key] > count[best]:
            best = key
    out.append(f"{first[best]} {count[best]}")
    print("\n".join(out))


main()
