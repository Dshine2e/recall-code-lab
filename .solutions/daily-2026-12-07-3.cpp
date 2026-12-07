#include <bits/stdc++.h>
using namespace std;

int main() {
    const int MX = 10000;
    vector<bool> comp(MX + 1, false);
    comp[0] = comp[1] = true;
    for (int i = 2; i * i <= MX; i++)
        if (!comp[i])
            for (int j = i * i; j <= MX; j += i) comp[j] = true;
    int q;
    cin >> q;
    while (q--) {
        int n;
        cin >> n;
        int cnt = 0, bp = -1;
        for (int p = n / 2; p >= 2; p--) {
            if (!comp[p] && !comp[n - p]) {
                cnt++;
                if (bp < 0) bp = p;
            }
        }
        cout << cnt << ' ' << bp << ' ' << n - bp << '\n';
    }
    return 0;
}
