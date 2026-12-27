import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    groups = {}
    order = []
    for w in data[1:1 + n]:
        key = "".join(sorted(w))
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append(w)
    print(len(order))
    big = [(-len(groups[k]), i, k) for i, k in enumerate(order) if len(groups[k]) >= 2]
    big.sort()
    if not big:
        print("NONE")
    for _, _, k in big:
        print(len(groups[k]), " ".join(groups[k]))

main()
