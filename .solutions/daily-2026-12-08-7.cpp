#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<ll> st(n);
    for (auto& x : st) cin >> x;
    sort(st.begin(), st.end());
    string out;
    for (int k = 0; k < m; k++) {
        ll x;
        cin >> x;
        int i = lower_bound(st.begin(), st.end(), x) - st.begin();
        bool has = false;
        ll best = 0;
        if (i > 0) { best = st[i - 1]; has = true; }
        if (i < n && (!has || st[i] - x < x - best)) { best = st[i]; has = true; }
        out += to_string(best) + " " + to_string(llabs(best - x)) + "\n";
    }
    cout << out;
    return 0;
}
