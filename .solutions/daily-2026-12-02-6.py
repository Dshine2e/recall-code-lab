import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    shelf = deque()
    left = 0
    for i in range(1, n + 1):
        x = int(data[i])
        if shelf and x < shelf[0]:
            shelf.appendleft(x)
            left += 1
        else:
            shelf.append(x)
    print(left)
    print(" ".join(map(str, shelf)))

main()
