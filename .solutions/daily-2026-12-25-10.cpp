#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int main() {
    int n;
    ll h;
    cin >> n >> h;
    vector<ll> f(n + 1), c(n + 1), d(n + 1), D(n + 1, 0), TD(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        cin >> f[i] >> c[i] >> d[i];
        D[i] = D[i - 1] + d[i];
        TD[i] = TD[i - 1] + (ll)i * d[i];
    }
    const ll INF = LLONG_MAX / 4;
    vector<pair<ll, int>> best(n + 1, {INF, 0});
    best[0] = {0, 0};
    for (int i = 1; i <= n; i++) {
        if (d[i] == 0) best[i] = best[i - 1];
        for (int j = 1; j <= i; j++) {
            if (f[j] < 0 || best[j - 1].first >= INF) continue;
            ll dem = D[i] - D[j - 1];
            ll held = (TD[i] - TD[j - 1]) - (ll)j * dem;   // 상자마다 묵힌 밤 수의 합
            pair<ll, int> cand = {best[j - 1].first + f[j] + c[j] * dem + h * held, best[j - 1].second + 1};
            if (cand < best[i]) best[i] = cand;
        }
    }
    cout << best[n].first << " " << best[n].second << "\n";
    return 0;
}
