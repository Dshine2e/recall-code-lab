#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<long long> a(n), b(n);
    for (auto &x : a) if (scanf("%lld", &x) != 1) return 0;
    for (auto &x : b) if (scanf("%lld", &x) != 1) return 0;
    long long total = 0, tank = 0;
    int start = 0;
    for (int i = 0; i < n; i++) {
        long long d = a[i] - b[i];
        total += d;
        tank += d;
        if (tank < 0) { start = i + 1; tank = 0; }
    }
    printf("%d\n", total >= 0 ? start + 1 : -1);
}
