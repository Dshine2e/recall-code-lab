#include <bits/stdc++.h>
using namespace std;

int n, m;
bool bad[11][11], used[11];
vector<int> seat, firstSeat;
long long cnt = 0;

void go() {
    if ((int)seat.size() == n) {
        if (!bad[seat.back()][1]) {
            cnt++;
            if (firstSeat.empty()) firstSeat = seat;
        }
        return;
    }
    for (int p = 2; p <= n; p++) {
        if (used[p] || bad[seat.back()][p]) continue;
        used[p] = true;
        seat.push_back(p);
        go();
        seat.pop_back();
        used[p] = false;
    }
}

int main() {
    cin >> n >> m;
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        bad[a][b] = bad[b][a] = true;
    }
    seat.push_back(1);
    used[1] = true;
    go();
    cout << cnt << '\n';
    if (cnt) {
        for (int i = 0; i < n; i++) cout << firstSeat[i] << (i + 1 < n ? ' ' : '\n');
    }
    return 0;
}
