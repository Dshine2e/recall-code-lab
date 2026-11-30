import sys
def main():
    data = sys.stdin.buffer.read().split()
    r, c = int(data[0]), int(data[1])
    prev = [0] * (c + 1)
    best = 0
    cnt = 0
    for i in range(r):
        row = data[2 + i]
        cur = [0] * (c + 1)
        for j in range(c):
            if row[j] == 46:  # '.'
                a = prev[j]; b = prev[j + 1]; d = cur[j]
                m = a if a < b else b
                if d < m:
                    m = d
                v = m + 1
                cur[j + 1] = v
                if v > best:
                    best = v; cnt = 1
                elif v == best:
                    cnt += 1
        prev = cur
    print(best, cnt if best else 0)
main()
