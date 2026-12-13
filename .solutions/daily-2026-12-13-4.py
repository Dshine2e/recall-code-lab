import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    coin = [0] * n
    w = 0
    out = []
    i = 2
    for _ in range(q):
        c = data[i]
        if c == b"R":
            w = (w + int(data[i + 1])) % n
            i += 2
        elif c == b"L":
            w = (w - int(data[i + 1])) % n
            i += 2
        elif c == b"P":
            coin[w] += int(data[i + 1])
            i += 2
        elif c == b"T":
            out.append(coin[w])
            coin[w] = 0
            i += 1
        elif c == b"S":
            out.append(coin[(w + int(data[i + 1])) % n])
            i += 2
        else:  # X a b
            a = (w + int(data[i + 1])) % n
            b = (w + int(data[i + 2])) % n
            coin[a], coin[b] = coin[b], coin[a]
            i += 3
    out.append(f"{w} {sum(coin)}")
    sys.stdout.write("\n".join(map(str, out)) + "\n")

main()
