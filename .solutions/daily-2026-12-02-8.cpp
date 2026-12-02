#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> pm(n);
    for (int i = 0; i < n; i++) {
        long long x;
        cin >> x;
        pm[i] = (i == 0) ? x : max(pm[i - 1], x);
    }
    string out;
    while (q--) {
        long long h;
        cin >> h;
        auto it = lower_bound(pm.begin(), pm.end(), h);
        out += (it == pm.end()) ? string("-1") : to_string(it - pm.begin() + 1);
        out += '\n';
    }
    cout << out;
    return 0;
}
