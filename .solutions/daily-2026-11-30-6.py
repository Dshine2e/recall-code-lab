import sys
def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    cost = [0] + [int(x) for x in data[2:2 + n]]
    adj = [[] for _ in range(n + 1)]
    p = 2 + n
    for _ in range(m):
        a = int(data[p]); b = int(data[p + 1]); p += 2
        adj[a].append(b); adj[b].append(a)
    seen = [False] * (n + 1)
    total = 0
    reps = []
    for s in range(1, n + 1):
        if seen[s]:
            continue
        seen[s] = True
        st = [s]
        best = s
        while st:
            v = st.pop()
            if cost[v] < cost[best] or (cost[v] == cost[best] and v < best):
                best = v
            for w in adj[v]:
                if not seen[w]:
                    seen[w] = True
                    st.append(w)
        total += cost[best]
        reps.append(best)
    reps.sort()
    print(len(reps), total)
    print(" ".join(map(str, reps)))
main()
