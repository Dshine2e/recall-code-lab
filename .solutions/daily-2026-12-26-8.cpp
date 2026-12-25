#include <bits/stdc++.h>
using namespace std;
typedef pair<long long, long long> P;  // (수입, -근무일 수), 클수록 좋음

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    const P NEG = {LLONG_MIN / 4, 0};
    P r0 = {0, 0}, w1 = NEG, w2 = NEG;
    for (int i = 0; i < n; i++) {
        long long a;
        cin >> a;
        P n0 = max({r0, w1, w2}), n1 = NEG, n2 = NEG;
        if (a >= 0) {
            n1 = {r0.first + a, r0.second - 1};
            if (w1.first >= 0) n2 = {w1.first + a, w1.second - 1};
        }
        r0 = n0; w1 = n1; w2 = n2;
    }
    P best = max({r0, w1, w2});
    cout << best.first << " " << -best.second << "\n";
}
