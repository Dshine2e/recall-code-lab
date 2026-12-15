#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<array<long long, 4>> s(n);
    vector<long long> xs, ys;
    for (auto& e : s) {
        cin >> e[0] >> e[1] >> e[2] >> e[3];
        xs.push_back(e[0]); xs.push_back(e[2]);
        ys.push_back(e[1]); ys.push_back(e[3]);
    }
    sort(xs.begin(), xs.end()); xs.erase(unique(xs.begin(), xs.end()), xs.end());
    sort(ys.begin(), ys.end()); ys.erase(unique(ys.begin(), ys.end()), ys.end());
    auto gxOf = [&](long long x) { return 2 * int(lower_bound(xs.begin(), xs.end(), x) - xs.begin()) + 1; };
    auto gyOf = [&](long long y) { return 2 * int(lower_bound(ys.begin(), ys.end(), y) - ys.begin()) + 1; };
    int W = 2 * (int)xs.size() + 1, H = 2 * (int)ys.size() + 1;
    vector<vector<char>> g(H, vector<char>(W, 0));
    for (auto& e : s) {
        int a = gxOf(min(e[0], e[2])), b = gxOf(max(e[0], e[2]));
        int c = gyOf(min(e[1], e[3])), d = gyOf(max(e[1], e[3]));
        for (int y = c; y <= d; y++)
            for (int x = a; x <= b; x++) g[y][x] = 1;
    }
    // 바깥(테두리)에서 먼저 채운 뒤 남은 덩어리를 센다
    vector<vector<char>> vis = g;
    auto fill = [&](int sy, int sx) {
        queue<pair<int, int>> q;
        q.push({sy, sx});
        vis[sy][sx] = 1;
        int dy[4] = {1, -1, 0, 0}, dx[4] = {0, 0, 1, -1};
        while (!q.empty()) {
            auto [y, x] = q.front(); q.pop();
            for (int k = 0; k < 4; k++) {
                int ny = y + dy[k], nx = x + dx[k];
                if (ny < 0 || nx < 0 || ny >= H || nx >= W || vis[ny][nx]) continue;
                vis[ny][nx] = 1;
                q.push({ny, nx});
            }
        }
    };
    fill(0, 0);  // 바깥 여백 칸은 모두 이어져 있다
    int closed = 0;
    for (int y = 0; y < H; y++)
        for (int x = 0; x < W; x++)
            if (!vis[y][x]) { closed++; fill(y, x); }
    cout << closed << '\n';
    return 0;
}
