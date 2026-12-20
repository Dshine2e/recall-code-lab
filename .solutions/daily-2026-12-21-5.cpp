#include <bits/stdc++.h>
using namespace std;

int main() {
    int r, c;
    long long d;
    if (scanf("%d %d %lld", &r, &c, &d) != 3) return 0;
    vector<long long> h(r * c);
    for (auto &x : h)
        if (scanf("%lld", &x) != 1) return 0;
    vector<int> dist(r * c, -1);
    queue<int> q;
    dist[0] = 0;
    q.push(0);
    int reach = 1;
    int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
    while (!q.empty()) {
        int v = q.front();
        q.pop();
        int i = v / c, j = v % c;
        for (int k = 0; k < 4; k++) {
            int ni = i + dr[k], nj = j + dc[k];
            if (ni < 0 || nj < 0 || ni >= r || nj >= c) continue;
            int u = ni * c + nj;
            if (dist[u] >= 0 || llabs(h[u] - h[v]) > d) continue;
            dist[u] = dist[v] + 1;
            reach++;
            q.push(u);
        }
    }
    printf("%d\n%d\n", dist[r * c - 1], reach);
    return 0;
}
