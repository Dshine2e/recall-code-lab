#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> c(n + 1), s(n + 1);
    for (int i = 1; i <= n; i++) cin >> c[i] >> s[i];
    vector<int> idx(n);
    iota(idx.begin(), idx.end(), 1);
    sort(idx.begin(), idx.end(), [&](int a, int b) {
        if (c[a] != c[b]) return c[a] < c[b];
        if (s[a] != s[b]) return s[a] > s[b];
        return a < b;
    });
    vector<int> rk(n + 1);
    for (int k = 0; k < n; k++) {
        if (k > 0 && c[idx[k]] == c[idx[k - 1]]) rk[idx[k]] = rk[idx[k - 1]] + 1;
        else rk[idx[k]] = 1;
    }
    sort(idx.begin(), idx.end(), [&](int a, int b) {
        if (rk[a] != rk[b]) return rk[a] < rk[b];
        if (s[a] != s[b]) return s[a] > s[b];
        return a < b;
    });
    for (int k = 0; k < n; k++) cout << idx[k] << (k + 1 < n ? ' ' : '\n');
    return 0;
}
