import sys

def main():
    data = sys.stdin.read().split()
    s, w = data[0], data[1]
    j = 0
    count = 0
    last = 0
    for i, c in enumerate(s, 1):
        if c == w[j]:
            j += 1
            if j == len(w):
                count += 1
                last = i
                j = 0
    print(count, last, j)

main()
