#include <bits/stdc++.h>
using namespace std;

static bool isPal(const string& s, int skip) {
    // skip 번째 글자를 뺀 문자열이 회문인지 (skip = -1 이면 빼지 않음)
    string r;
    for (int i = 0; i < (int)s.size(); i++)
        if (i != skip) r += s[i];
    int a = 0, b = (int)r.size() - 1;
    while (a < b) {
        if (r[a] != r[b]) return false;
        a++; b--;
    }
    return true;
}

int main() {
    int t;
    cin >> t;
    while (t--) {
        string s;
        cin >> s;
        if (isPal(s, -1)) { cout << 0 << '\n'; continue; }
        int ans = -1;
        for (int i = 0; i < (int)s.size(); i++)
            if (isPal(s, i)) { ans = i + 1; break; }
        cout << ans << '\n';
    }
    return 0;
}
