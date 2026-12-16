#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int r, c;
    cin >> r >> c;
    vector<string> g(r);
    for (auto& row : g) cin >> row;
    vector<int> first(26, -1), pairOf(r * c, -1);
    int s = -1, e = -1;
    for (int y = 0; y < r; y++)
        for (int x = 0; x < c; x++) {
            char ch = g[y][x];
            int id = y * c + x;
            if (ch == 'S') s = id;
            else if (ch == 'E') e = id;
            else if (ch >= 'a' && ch <= 'z') {
                int k = ch - 'a';
                if (first[k] < 0) first[k] = id;
                else { pairOf[id] = first[k]; pairOf[first[k]] = id; }
            }
        }
    vector<int> dist(r * c, -1);
    queue<int> q;
    dist[s] = 0;
    q.push(s);
    int dy[4] = {-1, 1, 0, 0}, dx[4] = {0, 0, -1, 1};
    while (!q.empty()) {
        int v = q.front(); q.pop();
        int y = v / c, x = v % c;
        for (int k = 0; k < 5; k++) {
            int w;
            if (k < 4) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny < 0 || ny >= r || nx < 0 || nx >= c) continue;
                w = ny * c + nx;
            } else {
                w = pairOf[v];
                if (w < 0) continue;
            }
            if (g[w / c][w % c] == '#' || dist[w] >= 0) continue;
            dist[w] = dist[v] + 1;
            q.push(w);
        }
    }
    cout << dist[e] << '\n';
    return 0;
}
