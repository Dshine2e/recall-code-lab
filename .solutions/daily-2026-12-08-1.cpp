#include <bits/stdc++.h>
using namespace std;

bool equalCounts(const array<int, 26>& c) {
    int v = -1;
    for (int x : c) {
        if (x == 0) continue;
        if (v == -1) v = x;
        else if (v != x) return false;
    }
    return v != -1;
}

int main() {
    int t;
    cin >> t;
    while (t--) {
        string s;
        cin >> s;
        array<int, 26> c{};
        for (char ch : s) c[ch - 'a']++;
        if (equalCounts(c)) { cout << "PERFECT\n"; continue; }
        bool ok = false;
        for (int i = 0; i < 26; i++) {
            if (c[i] == 0) continue;
            c[i]--;
            if (equalCounts(c)) ok = true;
            c[i]++;
        }
        cout << (ok ? "ONE" : "NO") << "\n";
    }
    return 0;
}
