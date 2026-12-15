#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, k;
    cin >> n >> k;
    vector<vector<int>> c(n, vector<int>(n));
    for (auto& row : c) for (auto& x : row) cin >> x;
    int full = 1 << n;
    vector<int> score(full, 0);
    for (int m = 1; m < full; m++) {
        // 가장 높은 사람을 빼고 계산
        int top = 31 - __builtin_clz(m);
        int rest = m ^ (1 << top);
        int s = score[rest];
        for (int j = 0; j < top; j++) if (rest >> j & 1) s += c[top][j];
        score[m] = s;
    }
    const long long NEG = LLONG_MIN / 4;
    // dp[m] = (최대 점수, 그때 최소 방 수)
    vector<long long> best(full, NEG);
    vector<int> rooms(full, 0);
    best[0] = 0;
    for (int m = 1; m < full; m++) {
        int low = m & -m;
        int rest = m ^ low;
        for (int sub = rest;; sub = (sub - 1) & rest) {
            int g = sub | low;
            if (__builtin_popcount(g) <= k) {
                long long cand = best[m ^ g] + score[g];
                int r = rooms[m ^ g] + 1;
                if (cand > best[m] || (cand == best[m] && r < rooms[m])) {
                    best[m] = cand;
                    rooms[m] = r;
                }
            }
            if (sub == 0) break;
        }
    }
    cout << best[full - 1] << ' ' << rooms[full - 1] << '\n';
    return 0;
}
