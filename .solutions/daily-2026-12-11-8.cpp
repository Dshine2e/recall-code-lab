#include <bits/stdc++.h>
using namespace std;

int main() {
    const long long MOD = 1000000007LL;
    int k;
    string s;
    cin >> k >> s;
    int n = s.size();
    vector<long long> dp(n + 1, 0);
    dp[0] = 1;
    for (int i = 1; i <= n; i++) {
        int d = s[i - 1] - '0';
        long long v = 0;
        if (d >= 1 && d <= k) v = dp[i - 1];
        if (i >= 2 && s[i - 2] != '0') {
            int two = (s[i - 2] - '0') * 10 + d;
            if (two <= k) v += dp[i - 2];
        }
        dp[i] = v % MOD;
    }
    cout << dp[n] << '\n';
    return 0;
}
