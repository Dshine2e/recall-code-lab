#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
struct Node { ll sum, pre, suf, best; };
int n;
vector<Node> tr;
Node merge(const Node &a, const Node &b) {
    return {a.sum + b.sum, max(a.pre, a.sum + b.pre), max(b.suf, b.sum + a.suf),
            max({a.best, b.best, a.suf + b.pre})};
}
void build(int k, int l, int r, const vector<ll> &v) {
    if (l == r) { tr[k] = {v[l], v[l], v[l], v[l]}; return; }
    int m = (l + r) / 2;
    build(2 * k, l, m, v);
    build(2 * k + 1, m + 1, r, v);
    tr[k] = merge(tr[2 * k], tr[2 * k + 1]);
}
void update(int k, int l, int r, int pos, ll val) {
    if (l == r) { tr[k] = {val, val, val, val}; return; }
    int m = (l + r) / 2;
    if (pos <= m) update(2 * k, l, m, pos, val);
    else update(2 * k + 1, m + 1, r, pos, val);
    tr[k] = merge(tr[2 * k], tr[2 * k + 1]);
}
Node query(int k, int l, int r, int ql, int qr) {
    if (ql <= l && r <= qr) return tr[k];
    int m = (l + r) / 2;
    if (qr <= m) return query(2 * k, l, m, ql, qr);
    if (ql > m) return query(2 * k + 1, m + 1, r, ql, qr);
    return merge(query(2 * k, l, m, ql, qr), query(2 * k + 1, m + 1, r, ql, qr));
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> n >> q;
    vector<ll> v(n + 1);
    for (int i = 1; i <= n; i++) cin >> v[i];
    tr.assign(4 * n + 4, {0, 0, 0, 0});
    build(1, 1, n, v);
    string out;
    while (q--) {
        int t;
        ll x, y;
        cin >> t >> x >> y;
        if (t == 1) update(1, 1, n, (int)x, y);
        else out += to_string(query(1, 1, n, (int)x, (int)y).best) + "\n";
    }
    cout << out;
}
