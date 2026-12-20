#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    long long k;
    scanf("%d %lld", &n, &k);
    map<long long, int> seen;
    long long total = 0;
    for (int i = 0; i < n; i++) {
        long long v;
        scanf("%lld", &v);
        auto it = seen.find(v - k);
        if (it != seen.end()) total += it->second;
        seen[v]++;
    }
    printf("%lld\n", total);
    return 0;
}
