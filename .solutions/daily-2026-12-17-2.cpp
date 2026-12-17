#include <bits/stdc++.h>
using namespace std;
int main() {
    string s;
    cin >> s;
    bool caps = false;
    string res;
    int flipped = 0;
    for (char c : s) {
        if (c == '^') caps = !caps;
        else if (caps && isalpha((unsigned char)c)) {
            res += isupper((unsigned char)c) ? (char)tolower(c) : (char)toupper(c);
            flipped++;
        } else res += c;
    }
    cout << res << "\n" << flipped << "\n";
}
