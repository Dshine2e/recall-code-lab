#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    getline(cin, s);
    string left = "qwertasdfgzxcvb";
    vector<char> hands;
    for (char ch : s) {
        if (ch == ' ' || ch == '\r') continue;
        hands.push_back(left.find(ch) != string::npos ? 'L' : 'R');
    }
    int lc = 0;
    for (char h : hands) if (h == 'L') lc++;
    int rc = (int)hands.size() - lc;
    int sw = 0, bestLen = 0, run = 0;
    char bestHand = '?';
    for (size_t i = 0; i < hands.size(); i++) {
        if (i > 0 && hands[i] != hands[i - 1]) { sw++; run = 0; }
        run++;
        if (run > bestLen) { bestLen = run; bestHand = hands[i]; }
    }
    cout << lc << ' ' << rc << '\n' << sw << '\n' << bestLen << ' ' << bestHand << '\n';
    return 0;
}
