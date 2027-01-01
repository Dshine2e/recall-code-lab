#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<long long> a(n);
    for (auto &x : a) if (scanf("%lld", &x) != 1) return 0;
    int l = 0, r = n - 1, t = 0, rc = 0;
    long long s[2] = {0, 0};
    while (l <= r) {
        if (a[r] > a[l]) { s[t] += a[r--]; rc++; }
        else s[t] += a[l++];
        t = 1 - t;
    }
    printf("%lld %lld\n%d\n", s[0], s[1], rc);
    return 0;
}
