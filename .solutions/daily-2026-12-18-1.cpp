#include <bits/stdc++.h>
using namespace std;

string convertName(const string& s) {
    bool hasUnder = false, hasUpper = false;
    for (char c : s) {
        if (c == '_') hasUnder = true;
        else if (isupper((unsigned char)c)) hasUpper = true;
    }
    if (hasUnder) {
        if (hasUpper) return "ERROR";
        if (s.front() == '_' || s.back() == '_' || s.find("__") != string::npos) return "ERROR";
        string r;
        bool up = false;
        for (char c : s) {
            if (c == '_') { up = true; continue; }
            r += up ? (char)toupper((unsigned char)c) : c;
            up = false;
        }
        return r;
    }
    if (!hasUpper) return s;
    if (!islower((unsigned char)s[0])) return "ERROR";
    string r;
    for (char c : s) {
        if (isupper((unsigned char)c)) { r += '_'; r += (char)tolower((unsigned char)c); }
        else r += c;
    }
    return r;
}

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        string s;
        cin >> s;
        cout << convertName(s) << "\n";
    }
    return 0;
}
