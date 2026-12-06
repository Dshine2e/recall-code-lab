#include <bits/stdc++.h>
using namespace std;

int n;
vector<vector<long long>> secMask;  // 분반이 쓰는 교시 집합(비트)
long long cnt = 0;
int best = -1;

int daysOf(long long mask) {
    int d = 0;
    for (int day = 0; day < 5; day++)
        if ((mask >> (day * 8)) & 0xFFLL) d++;
    return d;
}

void dfs(int i, long long mask) {
    if (i == n) {
        cnt++;
        int d = daysOf(mask);
        if (best == -1 || d < best) best = d;
        return;
    }
    for (long long s : secMask[i]) {
        if (mask & s) continue;
        dfs(i + 1, mask | s);
    }
}

int main() {
    cin >> n;
    secMask.assign(n, {});
    for (int i = 0; i < n; i++) {
        int k;
        cin >> k;
        for (int j = 0; j < k; j++) {
            int m;
            cin >> m;
            long long s = 0;
            for (int t = 0; t < m; t++) {
                int x;
                cin >> x;
                s |= 1LL << (x - 1);
            }
            secMask[i].push_back(s);
        }
    }
    dfs(0, 0);
    cout << cnt << "\n" << best << "\n";
    return 0;
}
