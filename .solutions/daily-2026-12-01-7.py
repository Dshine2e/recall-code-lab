import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    p = list(map(int, data[1:1 + n]))
    best = 0
    total = 0
    for x in reversed(p):
        if x > best:
            best = x
        else:
            total += best - x
    print(total)

main()
