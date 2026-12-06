#include <bits/stdc++.h>
using namespace std;

struct DSU {
    vector<int> p, r;
    DSU(int n) : p(n + 1), r(n + 1, 0) { iota(p.begin(), p.end(), 0); }
    int find(int x) { return p[x] == x ? x : p[x] = find(p[x]); }
    bool unite(int a, int b) {
        a = find(a), b = find(b);
        if (a == b) return false;
        if (r[a] < r[b]) swap(a, b);
        p[b] = a;
        if (r[a] == r[b]) r[a]++;
        return true;
    }
};

// 독립 구현: 끝까지 크루스칼을 돌려 숲의 간선을 모은 뒤, 필요한 개수만큼 앞에서부터 더한다.
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, k;
    cin >> n >> m >> k;
    DSU d(n);
    int c0 = n;
    vector<array<long long, 3>> e;
    for (int i = 0; i < m; i++) {
        long long u, v, c;
        cin >> u >> v >> c;
        if (c == 0) {
            if (d.unite((int)u, (int)v)) c0--;
        } else {
            e.push_back({c, u, v});
        }
    }
    sort(e.begin(), e.end());
    vector<long long> forest;
    for (auto& x : e)
        if (d.unite((int)x[1], (int)x[2])) forest.push_back(x[0]);
    long long cAll = c0 - (long long)forest.size();
    if (c0 < k || cAll > k) {
        cout << -1 << "\n";
        return 0;
    }
    long long need = c0 - k, sum = 0;
    for (long long i = 0; i < need; i++) sum += forest[i];
    cout << sum << "\n";
    return 0;
}
