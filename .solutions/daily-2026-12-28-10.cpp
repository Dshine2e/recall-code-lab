#include <bits/stdc++.h>
using namespace std;

struct DSU {
    vector<int> p, r;
    DSU(int n) : p(n + 1), r(n + 1, 0) { iota(p.begin(), p.end(), 0); }
    int find(int x) { while (p[x] != x) { p[x] = p[p[x]]; x = p[x]; } return x; }
    bool unite(int a, int b) {
        a = find(a); b = find(b);
        if (a == b) return false;
        if (r[a] < r[b]) swap(a, b);
        p[b] = a;
        if (r[a] == r[b]) r[a]++;
        return true;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    // 비용을 두 배 하고 새 업체면 1을 더한 키로 정렬: 같은 비용에서 기존 업체가 앞선다
    vector<tuple<long long, int, int>> e(m);
    for (auto &[key, u, v] : e) {
        long long w; int c;
        cin >> u >> v >> w >> c;
        key = w * 2 + c;
    }
    sort(e.begin(), e.end());
    DSU d(n);
    long long sum = 0;
    int cnt = 0, joined = 0;
    for (auto &[key, u, v] : e) {
        if (d.unite(u, v)) {
            sum += key / 2;
            cnt += key % 2;
            joined++;
        }
    }
    if (joined != n - 1) cout << -1 << "\n";
    else cout << sum << " " << cnt << "\n";
    return 0;
}
