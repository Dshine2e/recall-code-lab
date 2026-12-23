#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        string s;
        cin >> s;
        size_t at = s.find('@');
        string res;
        if (at != string::npos) {
            string local = s.substr(0, at), domain = s.substr(at + 1);
            int L = local.size();
            if (L == 1) res = "*";
            else if (L == 2) res = string(1, local[0]) + "*";
            else res = string(1, local[0]) + string(L - 2, '*') + local[L - 1];
            for (char &c : domain) c = tolower((unsigned char)c);
            res += "@" + domain;
        } else {
            string d;
            for (char c : s) if (isdigit((unsigned char)c)) d += c;
            int k = d.size();
            res = string(k - 4, '*') + "-" + d.substr(k - 4);
        }
        cout << res << "\n";
    }
}
