#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    // 좌표를 정렬된 집합으로 관리한다 (해시 대신 set<pair> 로 독립 구현)
    set<pair<long long, long long>> cells;
    long long total = 0;
    const int dx[4] = {1, -1, 0, 0}, dy[4] = {0, 0, 1, -1};
    string out;
    for (int i = 0; i < n; i++) {
        long long x, y;
        cin >> x >> y;
        if (!cells.count({x, y})) {
            int near = 0;
            for (int d = 0; d < 4; d++)
                if (cells.count({x + dx[d], y + dy[d]})) near++;
            total += 4 - 2 * near;
            cells.insert({x, y});
        }
        out += to_string(total);
        out += '\n';
    }
    cout << out << cells.size() << '\n';
    return 0;
}
