#include <bits/stdc++.h>
using namespace std;
int main() {
    int t;
    cin >> t;
    while (t--) {
        string s;
        cin >> s;
        int n = s.size(), c = 0;
        for (int i = 0, j = n - 1; i < j; i++, j--) {
            if (s[i] != s[j]) {
                c++;
                char m = min(s[i], s[j]);
                s[i] = s[j] = m;
            }
        }
        cout << c << ' ' << s << '\n';
    }
}
