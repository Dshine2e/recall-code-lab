#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

ll N;
// 고리 k 바깥(0..k-1)에 있는 칸 수
ll before(ll k) { ll m = N - 2 * k; return N * N - m * m; }

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int Q;
    cin >> N >> Q;
    string out;
    out.reserve(Q * 24);
    for (int i = 0; i < Q; i++) {
        int t;
        cin >> t;
        if (t == 1) {
            ll r, c;
            cin >> r >> c;
            ll k = min(min(r - 1, c - 1), min(N - r, N - c));
            ll m = N - 2 * k;
            ll lo = k + 1, hi = k + m;
            ll off;
            if (m == 1) off = 0;
            else if (r == lo) off = c - lo;
            else if (c == hi) off = (m - 1) + (r - lo);
            else if (r == hi) off = 2 * (m - 1) + (hi - c);
            else off = 3 * (m - 1) + (hi - r);
            out += to_string(before(k) + off + 1);
            out += '\n';
        } else {
            ll x;
            cin >> x;
            // before(k) <= x-1 인 가장 큰 k
            ll a = 0, b = (N - 1) / 2;
            while (a < b) {
                ll mid = (a + b + 1) / 2;
                if (before(mid) <= x - 1) a = mid; else b = mid - 1;
            }
            ll k = a, m = N - 2 * k;
            ll off = x - 1 - before(k);
            ll lo = k + 1, hi = k + m, r, c;
            ll s = m - 1;
            if (m == 1) { r = lo; c = lo; }
            else if (off < s) { r = lo; c = lo + off; }
            else if (off < 2 * s) { r = lo + (off - s); c = hi; }
            else if (off < 3 * s) { r = hi; c = hi - (off - 2 * s); }
            else { r = hi - (off - 3 * s); c = lo; }
            out += to_string(r) + " " + to_string(c) + "\n";
        }
    }
    cout << out;
    return 0;
}
