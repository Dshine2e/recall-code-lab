#include <bits/stdc++.h>
using namespace std;

array<int, 26> countLetters(const string& s) {
    array<int, 26> c{};
    for (char ch : s)
        if (ch >= 'a' && ch <= 'z') c[ch - 'a']++;
    return c;
}

int main() {
    string s, line;
    getline(cin, s);
    auto have = countLetters(s);
    int q;
    cin >> q;
    getline(cin, line);
    int ok = 0;
    for (int i = 0; i < q; i++) {
        getline(cin, line);
        auto need = countLetters(line);
        string res;
        for (int k = 0; k < 26; k++)
            if (need[k] > have[k]) res += " " + string(1, char('a' + k)) + to_string(need[k] - have[k]);
        if (res.empty()) { cout << "YES\n"; ok++; }
        else cout << "NO" << res << "\n";
    }
    cout << ok << "\n";
}
