#include <bits/stdc++.h>
using namespace std;
struct Node { int sum, mn; };  // 구간 합, 가장 작은 접두 합
int n, q;
vector<Node> t;
string s;
Node merge(const Node& a, const Node& b) { return {a.sum + b.sum, min(a.mn, a.sum + b.mn)}; }
void build(int x, int lo, int hi) {
    if (lo == hi) { int v = s[lo] == '(' ? 1 : -1; t[x] = {v, v}; return; }
    int mid = (lo + hi) / 2;
    build(2 * x, lo, mid); build(2 * x + 1, mid + 1, hi);
    t[x] = merge(t[2 * x], t[2 * x + 1]);
}
void update(int x, int lo, int hi, int pos) {
    if (lo == hi) { t[x].sum = -t[x].sum; t[x].mn = t[x].sum; return; }
    int mid = (lo + hi) / 2;
    if (pos <= mid) update(2 * x, lo, mid, pos); else update(2 * x + 1, mid + 1, hi, pos);
    t[x] = merge(t[2 * x], t[2 * x + 1]);
}
Node query(int x, int lo, int hi, int l, int r) {
    if (l <= lo && hi <= r) return t[x];
    int mid = (lo + hi) / 2;
    if (r <= mid) return query(2 * x, lo, mid, l, r);
    if (l > mid) return query(2 * x + 1, mid + 1, hi, l, r);
    return merge(query(2 * x, lo, mid, l, r), query(2 * x + 1, mid + 1, hi, l, r));
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> q >> s;
    t.assign(4 * n, {0, 0});
    build(1, 0, n - 1);
    string out;
    while (q--) {
        int type;
        cin >> type;
        if (type == 1) {
            int i; cin >> i;
            update(1, 0, n - 1, i - 1);
        } else {
            int l, r; cin >> l >> r;
            Node res = query(1, 0, n - 1, l - 1, r - 1);
            int low = min(0, res.mn);
            out += to_string(-low + (res.sum - low)) + '\n';
        }
    }
    cout << out;
}
