#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1000000007LL;
int L[1001][1001];
long long C[1001][1001];

int main() {
    string a, b;
    cin >> a >> b;
    int n = a.size(), m = b.size();
    // LCS 를 먼저 구하고, 초수열 길이 = n + m - LCS 를 이용해 앞쪽 접두사 기준으로 센다.
    // P[i][j]: a[0..i) 와 b[0..j) 의 가장 짧은 공통 초수열 길이, C: 그런 문자열 수
    for (int i = 0; i <= n; i++) { L[i][0] = i; C[i][0] = 1; }
    for (int j = 0; j <= m; j++) { L[0][j] = j; C[0][j] = 1; }
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            if (a[i - 1] == b[j - 1]) {
                L[i][j] = L[i - 1][j - 1] + 1;
                C[i][j] = C[i - 1][j - 1];
            } else {
                int x = L[i - 1][j], y = L[i][j - 1];
                L[i][j] = min(x, y) + 1;
                C[i][j] = 0;
                if (x == L[i][j] - 1) C[i][j] += C[i - 1][j];
                if (y == L[i][j] - 1) C[i][j] += C[i][j - 1];
                C[i][j] %= MOD;
            }
        }
    }
    // 사전순 최소 문자열은 앞에서부터 정해야 하므로 뒤쪽(접미사) 길이 표를 따로 만든다.
    vector<vector<int>> S(n + 1, vector<int>(m + 1));
    for (int i = n; i >= 0; i--) {
        for (int j = m; j >= 0; j--) {
            if (i == n) S[i][j] = m - j;
            else if (j == m) S[i][j] = n - i;
            else if (a[i] == b[j]) S[i][j] = S[i + 1][j + 1] + 1;
            else S[i][j] = min(S[i + 1][j], S[i][j + 1]) + 1;
        }
    }
    string res;
    int i = 0, j = 0;
    while (i < n || j < m) {
        if (i == n) { res += b[j++]; continue; }
        if (j == m) { res += a[i++]; continue; }
        if (a[i] == b[j]) { res += a[i]; i++; j++; continue; }
        char best = 'z' + 1;
        int choice = -1;
        if (S[i + 1][j] == S[i][j] - 1 && a[i] < best) { best = a[i]; choice = 0; }
        if (S[i][j + 1] == S[i][j] - 1 && b[j] < best) { best = b[j]; choice = 1; }
        res += best;
        if (choice == 0) i++; else j++;
    }
    cout << L[n][m] << "\n" << C[n][m] << "\n" << res << "\n";
    return 0;
}
