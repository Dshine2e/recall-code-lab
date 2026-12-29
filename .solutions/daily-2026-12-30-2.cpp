#include <bits/stdc++.h>
using namespace std;

int main() {
    string mode, key, text;
    getline(cin, mode);
    getline(cin, key);
    getline(cin, text);
    while (!mode.empty() && (mode.back() == '\r' || mode.back() == ' ')) mode.pop_back();
    while (!key.empty() && (key.back() == '\r' || key.back() == ' ')) key.pop_back();
    if (!text.empty() && text.back() == '\r') text.pop_back();
    int sign = (mode == "E") ? 1 : -1;
    size_t k = 0;
    string out;
    for (char ch : text) {
        if (isalpha((unsigned char)ch)) {
            char base = islower((unsigned char)ch) ? 'a' : 'A';
            int shift = key[k % key.size()] - 'a';
            int v = ((ch - base + sign * shift) % 26 + 26) % 26;
            out += char(base + v);
            k++;
        } else {
            out += ch;
        }
    }
    cout << out << "\n";
    return 0;
}
