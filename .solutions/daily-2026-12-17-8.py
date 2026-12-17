import sys
def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = data[1:1 + n]
    b = data[1 + n:1 + 2 * n]
    total = 0
    tank = 0
    start = 0
    for i in range(n):
        d = int(a[i]) - int(b[i])
        total += d
        tank += d
        if tank < 0:
            start = i + 1
            tank = 0
    print(start + 1 if total >= 0 else -1)
main()
