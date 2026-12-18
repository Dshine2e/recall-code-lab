#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> p(n + 1), c(n + 1), S(n + 1, 0), W(n + 1, 0);
    for (int i = 1; i <= n; i++) cin >> p[i];
    for (int i = 1; i <= n; i++) cin >> c[i];
    for (int i = 1; i <= n; i++) {
        S[i] = S[i - 1] + c[i];
        W[i] = W[i - 1] + c[i] * p[i];
    }
    auto people = [&](int a, int b) { return S[b] - S[a - 1]; };
    auto weighted = [&](int a, int b) { return W[b] - W[a - 1]; };
    int q;
    cin >> q;
    string out;
    while (q--) {
        int l, r, x;
        cin >> l >> r >> x;
        long long ans = 0;
        if (x >= l) {  // x 보다 왼쪽(또는 x 자신)에 있는 집들
            int e = min(r, x);
            ans += p[x] * people(l, e) - weighted(l, e);
        }
        if (x < r) {   // x 보다 오른쪽에 있는 집들
            int s = max(l, x + 1);
            ans += weighted(s, r) - p[x] * people(s, r);
        }
        out += to_string(ans) + '\n';
    }
    cout << out;
}
