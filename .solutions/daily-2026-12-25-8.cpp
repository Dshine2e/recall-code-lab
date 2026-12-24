#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> x(n), y(n);
    for (int i = 0; i < n; i++) cin >> x[i] >> y[i];
    vector<long long> ux = x, uy = y;
    sort(ux.begin(), ux.end());
    ux.erase(unique(ux.begin(), ux.end()), ux.end());
    sort(uy.begin(), uy.end());
    uy.erase(unique(uy.begin(), uy.end()), uy.end());
    vector<int> cx(n), cy(n);
    vector<int> col(ux.size() + 1, 0), row(uy.size() + 1, 0);
    for (int i = 0; i < n; i++) {
        cx[i] = lower_bound(ux.begin(), ux.end(), x[i]) - ux.begin() + 1;
        cy[i] = lower_bound(uy.begin(), uy.end(), y[i]) - uy.begin() + 1;
        col[cx[i]]++;
        row[cy[i]]++;
    }
    string out = to_string(ux.size()) + " " + to_string(uy.size()) + "\n";
    int best = 0, ways = 0;
    for (int i = 0; i < n; i++) {
        out += to_string(cx[i]) + " " + to_string(cy[i]) + "\n";
        int v = col[cx[i]] + row[cy[i]] - 1;
        if (v > best) { best = v; ways = 1; }
        else if (v == best) ways++;
    }
    out += to_string(best) + " " + to_string(ways) + "\n";
    cout << out;
    return 0;
}
