#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> q;
    vector<int> qs(q);
    int mx = 1;
    for (auto& x : qs) { cin >> x; mx = max(mx, x); }
    vector<int> spf(mx + 1, 0);
    for (int i = 2; i <= mx; i++)
        if (spf[i] == 0)
            for (int j = i; j <= mx; j += i)
                if (spf[j] == 0) spf[j] = i;
    string out;
    for (int n : qs) {
        long long d = 1;
        while (n > 1) {
            int p = spf[n], e = 0;
            while (n % p == 0) { n /= p; e++; }
            d *= 2 * e + 1;
        }
        out += to_string((d + 1) / 2);
        out += '\n';
    }
    cout << out;
    return 0;
}
