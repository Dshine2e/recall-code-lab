#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    long long W;
    cin >> n >> W;
    vector<long long> w(n);
    vector<int> v(n);
    int sum = 0;
    for (int i = 0; i < n; i++) { cin >> w[i] >> v[i]; sum += v[i]; }
    const long long INF = LLONG_MAX / 2;
    vector<long long> dp(sum + 1, INF);
    dp[0] = 0;
    for (int i = 0; i < n; i++)
        for (int s = sum; s >= v[i]; s--)
            if (dp[s - v[i]] < INF) dp[s] = min(dp[s], dp[s - v[i]] + w[i]);
    for (int s = sum; s >= 0; s--)
        if (dp[s] <= W) { cout << s << " " << dp[s] << "\n"; break; }
}
