#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k, L;
    cin >> n >> k >> L;
    vector<int> diff(L + 1, 0);
    for (int i = 0; i < n; i++) {
        int s, e;
        cin >> s >> e;
        diff[s]++;
        diff[e]--;
    }
    int cur = 0, mx = 0, over = 0, run = 0, best = 0, bestStart = -1;
    for (int t = 0; t < L; t++) {
        cur += diff[t];
        mx = max(mx, cur);
        if (cur > k) {
            over++;
            run++;
            if (run > best) { best = run; bestStart = t - run + 1; }
        } else {
            run = 0;
        }
    }
    cout << mx << "\n" << over << "\n" << best << " " << bestStart << "\n";
    return 0;
}
