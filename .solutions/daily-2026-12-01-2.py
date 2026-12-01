import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    a = [int(x) for x in data[1:1 + n]]
    present = [x for x in a if x != -1]
    if not present:
        print(0)
        print("-")
        return
    s, c = sum(present), len(present)
    picked = [str(i + 1) for i, x in enumerate(a) if x != -1 and x * c >= s]
    print(len(picked))
    print(" ".join(picked))

main()
