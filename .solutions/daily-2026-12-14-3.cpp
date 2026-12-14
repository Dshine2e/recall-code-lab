#include <bits/stdc++.h>
using namespace std;

long long g(long long a, long long b) { return b == 0 ? a : g(b, a % b); }

int main() {
    int n;
    long long t;
    cin >> n >> t;
    vector<long long> p(n);
    for (auto &x : p) cin >> x;
    long long l = 1;
    for (auto x : p) l = l / g(l, x) * x;
    long long bv = -1;
    int bi = 0, bj = 0;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++) {
            long long v = p[i] / g(p[i], p[j]) * p[j];
            if (bv < 0 || v < bv) { bv = v; bi = i + 1; bj = j + 1; }
        }
    cout << l << '\n' << t / l << '\n' << bi << ' ' << bj << ' ' << bv << '\n';
    return 0;
}
