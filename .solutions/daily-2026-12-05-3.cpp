#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    getline(cin, s);
    if (!s.empty() && s.back() == '\r') s.pop_back();
    const string keys[10] = {"", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"};
    string out;
    char prev = 0;
    int presses = 0;
    for (char ch : s) {
        char btn = '0';
        int times = 1;
        if (ch != ' ') {
            for (int d = 2; d <= 9; d++) {
                size_t p = keys[d].find(ch);
                if (p != string::npos) { btn = char('0' + d); times = (int)p + 1; break; }
            }
        }
        if (btn == prev) out += '_';
        out += string(times, btn);
        presses += times;
        prev = btn;
    }
    cout << out << '\n' << presses << '\n';
}
