#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> s(n + 2, 0), c(n + 2, 0);
    while (q--) {
        long long l, r, k;
        cin >> l >> r >> k;
        s[l] += k; s[r + 1] -= k;
        c[l] += k * (1 - l); c[r + 1] -= k * (1 - l);
    }
    long long a = 0, b = 0, best = LLONG_MIN;
    int bi = 0;
    string out;
    for (int i = 1; i <= n; i++) {
        a += s[i]; b += c[i];
        long long v = a * i + b;
        if (i > 1) out += ' ';
        out += to_string(v);
        if (v > best) { best = v; bi = i; }
    }
    cout << out << "\n" << best << " " << bi << "\n";
}
