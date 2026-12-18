#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long L, T;
    cin >> n >> L >> T;
    vector<long long> p(n), g(n);
    for (int i = 0; i < n; i++) {
        char d;
        cin >> p[i] >> d;
        g[i] = (d == 'R') ? p[i] + T : p[i] - T;
    }
    vector<int> idx(n);
    iota(idx.begin(), idx.end(), 0);
    sort(idx.begin(), idx.end(), [&](int a, int b) { return p[a] < p[b]; });
    sort(g.begin(), g.end());
    int lo = 0, hi = n;  // [lo, hi) 가 다리 위에 남은 유령 위치
    while (lo < n && g[lo] <= 0) lo++;
    while (hi > lo && g[hi - 1] >= L) hi--;
    vector<long long> ans(n, -1);
    for (int k = lo; k < hi; k++) ans[idx[k]] = g[k];
    string out = to_string(hi - lo) + "\n";
    for (int i = 0; i < n; i++) {
        if (ans[i] < 0) out += "OUT\n";
        else out += to_string(ans[i]) + "\n";
    }
    cout << out;
}
