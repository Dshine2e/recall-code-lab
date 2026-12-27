#include <bits/stdc++.h>
using namespace std;

vector<int> par;

int findp(int x) {
    int r = x;
    while (par[r] != r) r = par[r];
    while (par[x] != r) { int nx = par[x]; par[x] = r; x = nx; }
    return r;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    par.resize(n + 2);
    iota(par.begin(), par.end(), 0);
    long long walk = 0;
    string out;
    while (q--) {
        int t;
        cin >> t;
        if (t == 1) {
            int p;
            cin >> p;
            int x = findp(p);
            long long steps;
            if (x == n + 1) {
                x = findp(1);
                steps = (long long)(n - p) + x;   // p→n 까지, 그리고 1부터 x 까지
            } else {
                steps = x - p;
            }
            if (x == n + 1) { out += "-1\n"; continue; }
            par[x] = x + 1;
            walk += steps;
            out += to_string(x) + "\n";
        } else {
            int l, r;
            cin >> l >> r;
            int c = 0;
            for (int x = findp(l); x <= r; x = findp(x)) {
                par[x] = x + 1;
                c++;
            }
            out += to_string(c) + "\n";
        }
    }
    out += to_string(walk) + "\n";
    cout << out;
    return 0;
}
