#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int n; cin >> n;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    // 거꾸로 생각하지 않고 BFS 층처럼: 층마다 닿는 범위 [lo, hi]
    long long lo = 0, hi = 0; int steps = 0;
    while (hi < n - 1) {
        long long nh = hi;
        for (long long i = lo; i <= hi; i++) nh = max(nh, i + a[i]);
        if (nh == hi) { cout << -1 << ' ' << hi + 1 << '\n'; return 0; }
        lo = hi + 1; hi = min<long long>(nh, n - 1); steps++;
    }
    cout << steps << '\n';
}
