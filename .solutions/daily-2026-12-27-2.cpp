#include <bits/stdc++.h>
using namespace std;
int main() {
    int r, c;
    cin >> r >> c;
    int L = (min(r, c) + 1) / 2;
    vector<long long> cnt(L, 0), tot(L, 0);
    for (int i = 0; i < r; i++)
        for (int j = 0; j < c; j++) {
            long long v; cin >> v;
            int k = min(min(i, j), min(r - 1 - i, c - 1 - j));
            cnt[k]++; tot[k] += v;
        }
    int best = 0;
    for (int k = 0; k < L; k++) {
        cout << cnt[k] << ' ' << tot[k] << '\n';
        if (tot[k] > tot[best]) best = k;
    }
    cout << best + 1 << '\n';
}
