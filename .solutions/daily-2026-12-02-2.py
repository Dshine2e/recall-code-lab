import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    g = data[1:1 + n]
    lr = all(g[i][j] == g[i][n - 1 - j] for i in range(n) for j in range(n))
    ud = all(g[i][j] == g[n - 1 - i][j] for i in range(n) for j in range(n))
    dg = all(g[i][j] == g[j][i] for i in range(n) for j in range(n))
    rot = all(g[i][j] == g[n - 1 - i][n - 1 - j] for i in range(n) for j in range(n))
    for ok in (lr, ud, dg, rot):
        print("YES" if ok else "NO")

main()
