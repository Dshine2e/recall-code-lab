#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<long long> a(n);
    for (auto &x : a) if (scanf("%lld", &x) != 1) return 0;
    sort(a.begin(), a.end());
    a.erase(unique(a.begin(), a.end()), a.end());
    long long bestLen = 0, bestStart = 0;
    size_t i = 0;
    while (i < a.size()) {
        size_t j = i;
        while (j + 1 < a.size() && a[j + 1] == a[j] + 1) j++;
        long long len = (long long)(j - i + 1);
        if (len > bestLen) { bestLen = len; bestStart = a[i]; }
        i = j + 1;
    }
    printf("%lld %lld\n", bestLen, bestStart);
    return 0;
}
