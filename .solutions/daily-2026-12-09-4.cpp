#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    string s;
    cin >> n >> k >> s;
    unordered_map<string, int> cnt;
    cnt.reserve(1 << 19);
    for (int i = 0; i + k <= n; i++) cnt[s.substr(i, k)]++;
    string best;
    int bc = 0;
    for (auto &[piece, c] : cnt) {
        if (c > bc || (c == bc && piece < best)) {
            best = piece;
            bc = c;
        }
    }
    cout << cnt.size() << "\n" << best << " " << bc << "\n";
    return 0;
}
