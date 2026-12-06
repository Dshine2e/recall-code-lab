#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long f;
    cin >> n >> f;
    vector<long long> p(n + 1);
    for (int i = 1; i <= n; i++) cin >> p[i];
    const long long NEG = LLONG_MIN / 4;
    // a[i]: i일이 끝났을 때 빈 창고, b[i]: 보관 중, c[i]: i일에 판 상태
    vector<long long> a(n + 1), b(n + 1), c(n + 1);
    a[0] = 0;
    b[0] = NEG;
    c[0] = NEG;
    for (int i = 1; i <= n; i++) {
        a[i] = max(a[i - 1], c[i - 1]);
        b[i] = max(b[i - 1], a[i - 1] - p[i]);
        c[i] = (b[i - 1] == NEG) ? NEG : b[i - 1] + p[i] - f;
    }
    cout << max(a[n], c[n]) << "\n";
    return 0;
}
