#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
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
    cout << bestLen << ' ' << bestStart << '\n';
    return 0;
}
