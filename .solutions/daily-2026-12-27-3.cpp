#include <bits/stdc++.h>
using namespace std;
int main() {
    int n; cin >> n;
    vector<long long> p(n);
    for (auto &x : p) cin >> x;
    int lo = 0, hi = 0;
    long long g = 0, d = 0; int gi = -1, gj = -1, di = -1, dj = -1;
    for (int j = 1; j < n; j++) {
        if (p[j] - p[lo] > g) { g = p[j] - p[lo]; gi = lo; gj = j; }
        if (p[hi] - p[j] > d) { d = p[hi] - p[j]; di = hi; dj = j; }
        if (p[j] < p[lo]) lo = j;
        if (p[j] > p[hi]) hi = j;
    }
    if (gi < 0) cout << "NONE\n"; else cout << g << ' ' << gi + 1 << ' ' << gj + 1 << '\n';
    if (di < 0) cout << "NONE\n"; else cout << d << ' ' << di + 1 << ' ' << dj + 1 << '\n';
}
