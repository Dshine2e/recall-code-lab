#include <bits/stdc++.h>
using namespace std;

int main() {
    int t;
    cin >> t;
    while (t--) {
        string s;
        cin >> s;
        int n = s.size();
        int rest = 0;
        for (int i = n - 2, pos = 2; i >= 0; i--, pos++) {
            int d = s[i] - '0';
            if (pos % 2 == 0) {
                d *= 2;
                if (d > 9) d = d / 10 + d % 10;
            }
            rest += d;
        }
        int last = s[n - 1] - '0';
        if ((rest + last) % 10 == 0) cout << "OK\n";
        else cout << "FIX " << (10 - rest % 10) % 10 << "\n";
    }
    return 0;
}
