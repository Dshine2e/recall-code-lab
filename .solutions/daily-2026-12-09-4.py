import sys

def main():
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    s = data[2]
    cnt = {}
    for i in range(n - k + 1):
        piece = s[i:i + k]
        cnt[piece] = cnt.get(piece, 0) + 1
    best = None
    for piece, c in cnt.items():
        if best is None or c > cnt[best] or (c == cnt[best] and piece < best):
            best = piece
    print(len(cnt))
    print(best, cnt[best])

main()
