#include <bits/stdc++.h>
using namespace std;
int main() {
    int n; string raw;
    cin >> n >> raw;
    // 이웃한 같은 색은 한 번에 칠해도 손해가 없으므로 하나로 합친다
    string s;
    for (char c : raw) if (s.empty() || s.back() != c) s += c;
    int m = s.size();
    // f[i][j]: s[i..j] 최소 횟수, i > j 이면 0
    vector<vector<int>> f(m + 1, vector<int>(m + 1, 0));
    auto get = [&](int i, int j) { return i > j ? 0 : f[i][j]; };
    for (int len = 1; len <= m; len++) {
        for (int i = 0; i + len - 1 < m; i++) {
            int j = i + len - 1;
            // i 칸만 따로 한 번 칠하는 경우
            int best = 1 + get(i + 1, j);
            // i 칸의 붓질을 같은 색 k 칸까지 늘리는 경우
            for (int k = i + 1; k <= j; k++)
                if (s[k] == s[i]) best = min(best, get(i + 1, k - 1) + get(k, j));
            f[i][j] = best;
        }
    }
    cout << f[0][m - 1] << '\n';
}
