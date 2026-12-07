#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<long long, int>> ev;
    ev.reserve(2 * n);
    for (int i = 1; i <= n; i++) {
        long long l, r;
        cin >> l >> r;
        ev.push_back({l, i});
        ev.push_back({r, -i});
    }
    sort(ev.begin(), ev.end());
    vector<long long> ans(n + 1, 0);
    int cnt = 0;
    long long idsum = 0, prev = 0;
    for (auto& [x, e] : ev) {
        if (cnt == 1) ans[idsum] += x - prev;
        cnt += (e > 0 ? 1 : -1);
        idsum += e;
        prev = x;
    }
    string out;
    for (int i = 1; i <= n; i++) { out += to_string(ans[i]); out += '\n'; }
    cout << out;
    return 0;
}
