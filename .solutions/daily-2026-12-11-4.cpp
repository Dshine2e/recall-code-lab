#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    scanf("%d", &n);
    vector<long long> a(n);
    for (auto &x : a) scanf("%lld", &x);
    long long g = 0;
    for (int i = 1; i < n; i++) g = __gcd(g, llabs(a[i] - a[0]));
    if (g == 0) { printf("-1\n"); return 0; }
    long long cnt = 0, small = 0;
    for (long long d = 1; d * d <= g; d++) {
        if (g % d == 0) {
            cnt += (d * d == g) ? 1 : 2;
            if (small == 0 && d >= 2) small = d;
        }
    }
    cnt--;
    if (cnt == 0) { printf("0\n"); return 0; }
    if (small == 0) small = g;
    printf("%lld\n%lld %lld\n", cnt, small, g);
    return 0;
}
