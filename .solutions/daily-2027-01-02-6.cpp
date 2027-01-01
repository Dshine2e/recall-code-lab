#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    long long d;
    if (scanf("%d %lld", &n, &d) != 2) return 0;
    vector<long long> h(n);
    for (auto &x : h) if (scanf("%lld", &x) != 1) return 0;
    sort(h.begin(), h.end());
    long long pairs = 0;
    int group = 0;
    for (int i = 0; i < n; i++) {
        // number of j > i with h[j] <= h[i] + d
        int j = int(upper_bound(h.begin(), h.end(), h[i] + d) - h.begin());
        pairs += j - i - 1;
        group = max(group, j - i);
    }
    printf("%lld\n%d\n", pairs, group);
    return 0;
}
