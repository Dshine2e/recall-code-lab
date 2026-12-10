#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<long long> h(n);
    for (auto &x : h) if (scanf("%lld", &x) != 1) return 0;
    vector<long long> L(n), R(n);
    for (int i = 0; i < n; i++) L[i] = max(h[i], i ? L[i - 1] : 0LL);
    for (int i = n - 1; i >= 0; i--) R[i] = max(h[i], i + 1 < n ? R[i + 1] : 0LL);
    long long total = 0;
    for (int i = 0; i < n; i++) total += min(L[i], R[i]) - h[i];
    printf("%lld\n", total);
}
