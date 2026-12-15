#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, target;
    cin >> n >> target;
    const int INF = INT_MAX / 2;
    vector<int> dp(target + 1, INF), nd(target + 1);
    dp[0] = 0;
    for (int i = 0; i < n; i++) {
        int v, c;
        cin >> v >> c;
        // 나머지 r 별로 r, r+v, r+2v, ... 를 보며 최근 c+1 칸 안의 (dp - 인덱스) 최솟값을 단조 덱으로 유지
        for (int r = 0; r < v && r <= target; r++) {
            deque<pair<int, int>> dq;  // (j, dp[r + j*v] - j)
            for (int j = 0; r + j * v <= target; j++) {
                int s = r + j * v;
                int key = dp[s] >= INF ? INF : dp[s] - j;
                while (!dq.empty() && dq.back().second >= key) dq.pop_back();
                dq.push_back({j, key});
                while (dq.front().first < j - c) dq.pop_front();
                int best = dq.front().second;
                nd[s] = best >= INF ? INF : best + j;
            }
        }
        dp.swap(nd);
    }
    cout << (dp[target] >= INF ? -1 : dp[target]) << '\n';
    return 0;
}
