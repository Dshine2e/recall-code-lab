#include <bits/stdc++.h>
using namespace std;

int main() {
    string s, w;
    cin >> s >> w;
    size_t j = 0;
    int cnt = 0, last = 0;
    for (size_t i = 0; i < s.size(); i++) {
        if (s[i] == w[j]) {
            j++;
            if (j == w.size()) {
                cnt++;
                last = (int)i + 1;
                j = 0;
            }
        }
    }
    cout << cnt << ' ' << last << ' ' << j << '\n';
    return 0;
}
