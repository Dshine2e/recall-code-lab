#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, w;
    cin >> n >> w;
    vector<int> len(n);
    for (auto& x : len) cin >> x;
    // best[i] = 단어 i 부터 끝까지 나눌 때 (비용, 줄 수) 최소
    vector<pair<long long, int>> best(n + 1, {0, 0});
    for (int i = n - 1; i >= 0; i--) {
        pair<long long, int> cur = {LLONG_MAX, INT_MAX};
        int width = -1;
        for (int j = i; j < n; j++) {
            width += len[j] + 1;
            if (width > w) break;
            pair<long long, int> cand;
            if (j == n - 1) cand = {0, 1};
            else {
                long long gap = w - width;
                cand = {best[j + 1].first + gap * gap, best[j + 1].second + 1};
            }
            cur = min(cur, cand);
        }
        best[i] = cur;
    }
    cout << best[0].first << ' ' << best[0].second << '\n';
    return 0;
}
