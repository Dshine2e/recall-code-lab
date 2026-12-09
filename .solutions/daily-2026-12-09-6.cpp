#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    long long cap;
    cin >> n >> m >> cap;
    vector<long long> d(n + 2, 0);
    for (int k = 0; k < m; k++) {
        int a, b;
        long long c;
        cin >> a >> b >> c;
        d[a] += c;
        d[b] -= c;
    }
    long long load = 0, best = 0;
    int over = 0, first = -1;
    for (int i = 1; i <= n - 1; i++) {
        load += d[i];
        best = max(best, load);
        if (load > cap) {
            over++;
            if (first == -1) first = i;
        }
    }
    cout << best << "\n" << over << "\n" << first << "\n";
    return 0;
}
