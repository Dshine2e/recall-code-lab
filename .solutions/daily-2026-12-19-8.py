import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    color = [0] + [int(x) for x in data[1:1 + n]]
    adj = [[] for _ in range(n + 1)]
    idx = 1 + n
    for _ in range(n - 1):
        u, v = int(data[idx]), int(data[idx + 1])
        idx += 2
        adj[u].append(v)
        adj[v].append(u)
    path = {}  # 색 → 지금 경로 위에 있는 그 색 정점들(위에서부터)
    for col in color[1:]:
        path[col] = []
    ans = [0] * (n + 1)
    visited = [False] * (n + 1)
    # 음수는 '나오기' 표시
    todo = [1]
    while todo:
        v = todo.pop()
        if v > 0:
            visited[v] = True
            lst = path[color[v]]
            ans[v] = lst[-1] if lst else 0
            lst.append(v)
            todo.append(-v)
            for u in adj[v]:
                if not visited[u]:
                    todo.append(u)
        else:
            path[color[-v]].pop()
    res = ans[1:]
    print(" ".join(map(str, res)))
    print(res.count(0))


main()
