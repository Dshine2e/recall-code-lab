#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string s, p;
    int q;
    cin >> s >> p >> q;
    int n = s.size(), m = p.size();
    vector<int> pre(n + 1, 0);
    for (int i = 0; i < n; i++) {
        bool ok = i + m <= n && s.compare(i, m, p) == 0;
        pre[i + 1] = pre[i] + (ok ? 1 : 0);
    }
    string out;
    while (q--) {
        int l, r;
        cin >> l >> r;
        int last = r - m + 1;
        int ans = last < l ? 0 : pre[last] - pre[l - 1];
        out += to_string(ans);
        out += '\n';
    }
    cout << out;
    return 0;
}
