#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    cin >> s;
    int n = s.size();
    auto match = [](char a, char b) {
        bool closer = (b == ')' || b == ']' || b == '}');
        if (a == '?') return b == '?' || closer;
        if (a == '(') return b == '?' || b == ')';
        if (a == '[') return b == '?' || b == ']';
        if (a == '{') return b == '?' || b == '}';
        return false;
    };
    // dp[i][j] : 닫힌 구간 s[i..j] 의 답, i > j 이면 0
    vector<vector<int>> dp(n + 1, vector<int>(n + 1, 0));
    auto get = [&](int i, int j) { return i > j ? 0 : dp[i][j]; };
    for (int len = 2; len <= n; len++)
        for (int i = 0; i + len - 1 < n; i++) {
            int j = i + len - 1;
            int best = get(i + 1, j);
            for (int k = i + 1; k <= j; k++)
                if (match(s[i], s[k])) best = max(best, 2 + get(i + 1, k - 1) + get(k + 1, j));
            dp[i][j] = best;
        }
    printf("%d\n", n ? get(0, n - 1) : 0);
    return 0;
}
