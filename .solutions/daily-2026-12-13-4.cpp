#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    long long n;
    int q;
    cin >> n >> q;
    vector<long long> coin(n, 0);
    long long w = 0;
    string out;
    for (int t = 0; t < q; t++) {
        char c;
        cin >> c;
        if (c == 'R') {
            long long k; cin >> k;
            w = (w + k) % n;
        } else if (c == 'L') {
            long long k; cin >> k;
            w = ((w - k) % n + n) % n;
        } else if (c == 'P') {
            long long x; cin >> x;
            coin[w] += x;
        } else if (c == 'T') {
            out += to_string(coin[w]) + '\n';
            coin[w] = 0;
        } else if (c == 'S') {
            long long d; cin >> d;
            out += to_string(coin[(w + d) % n]) + '\n';
        } else {
            long long a, b; cin >> a >> b;
            swap(coin[(w + a) % n], coin[(w + b) % n]);
        }
    }
    long long total = 0;
    for (long long v : coin) total += v;
    out += to_string(w) + ' ' + to_string(total) + '\n';
    cout << out;
    return 0;
}
