#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, k;
    string s;
    cin >> n >> k >> s;
    // 남길 자리마다 가능한 범위에서 가장 작은 숫자(같으면 가장 앞)를 고른다: 숫자별 위치 목록 사용
    vector<vector<int>> pos(10);
    for (int i = 0; i < n; i++) pos[s[i] - '0'].push_back(i);
    vector<size_t> ptr(10, 0);
    int keep = n - k, cur = 0;
    string res;
    for (int t = 0; t < keep; t++) {
        int limit = n - (keep - t);  // 이번 자리는 [cur, limit] 에서 고른다
        for (int d = 0; d < 10; d++) {
            while (ptr[d] < pos[d].size() && pos[d][ptr[d]] < cur) ptr[d]++;
            if (ptr[d] < pos[d].size() && pos[d][ptr[d]] <= limit) {
                res.push_back(char('0' + d));
                cur = pos[d][ptr[d]] + 1;
                break;
            }
        }
    }
    cout << res << "\n";
    return 0;
}
