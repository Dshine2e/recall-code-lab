import sys

def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    deck = list(range(1, n + 1))
    pos = 2
    for _ in range(m):
        cmd = data[pos]
        pos += 1
        if cmd == "CUT":
            k = int(data[pos]); pos += 1
            deck = deck[k:] + deck[:k]
        elif cmd == "TURN":
            k = int(data[pos]); pos += 1
            deck = deck[:k][::-1] + deck[k:]
        else:
            half = (n + 1) // 2
            a, b = deck[:half], deck[half:]
            new = []
            for i in range(half):
                new.append(a[i])
                if i < len(b):
                    new.append(b[i])
            deck = new
    print(*deck)
    print(sum(1 for i in range(n) if deck[i] == i + 1))

main()
