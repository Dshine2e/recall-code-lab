#include <bits/stdc++.h>
using namespace std;

long long dp[101][101][101];  // 앞 i개 물건까지, 무게 정확히 a 이하 b 이하 (2차원을 물건마다 새로 쓰는 3차원 표)

int main() {
    int n, W, V;
    scanf("%d %d %d", &n, &W, &V);
    vector<int> w(n + 1), v(n + 1);
    vector<long long> c(n + 1);
    for (int i = 1; i <= n; i++) scanf("%d %d %lld", &w[i], &v[i], &c[i]);
    for (int i = 1; i <= n; i++)
        for (int a = 0; a <= W; a++)
            for (int b = 0; b <= V; b++) {
                dp[i][a][b] = dp[i - 1][a][b];
                if (a >= w[i] && b >= v[i])
                    dp[i][a][b] = max(dp[i][a][b], dp[i - 1][a - w[i]][b - v[i]] + c[i]);
            }
    printf("%lld\n", dp[n][W][V]);
    return 0;
}
