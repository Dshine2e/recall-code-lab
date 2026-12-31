#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, k;
    string s;
    cin >> n >> k >> s;
    vector<int> endAt(n + 1, 0);
    int flips = 0;
    long long ops = 0;
    for (int i = 0; i < n; i++) {
        flips -= endAt[i];
        int on = (s[i] == '1') ^ (flips % 2);
        if (!on) {
            if (i + k > n) { cout << -1 << "\n"; return 0; }
            ops++;
            flips++;
            endAt[i + k]++;
        }
    }
    cout << ops << "\n";
    return 0;
}
