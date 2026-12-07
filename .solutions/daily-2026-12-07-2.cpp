#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    cin >> s;
    int n = s.size();
    for (int k = 0; k < n; k++) {
        bool ok = true;
        for (int i = k, j = n - 1; i < j; i++, j--) {
            if (s[i] != s[j]) { ok = false; break; }
        }
        if (ok) {
            string add = s.substr(0, k);
            reverse(add.begin(), add.end());
            cout << k << '\n' << s + add << '\n';
            break;
        }
    }
    return 0;
}
