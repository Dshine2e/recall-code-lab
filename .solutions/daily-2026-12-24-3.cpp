#include <bits/stdc++.h>
using namespace std;
const string DIG = "0123456789ABCDEF";
int hv(char c) { return DIG.find((char)toupper((unsigned char)c)); }
int main() {
    int n;
    string line;
    getline(cin, line);
    n = stoi(line);
    for (int i = 0; i < n; i++) {
        getline(cin, line);
        while (!line.empty() && (line.back() == '\r' || line.back() == ' ')) line.pop_back();
        if (line[0] == '#') {
            string h = line.substr(1);
            if (h.size() == 3) h = string(2, h[0]) + string(2, h[1]) + string(2, h[2]);
            for (int k = 0; k < 3; k++) {
                if (k) cout << ' ';
                cout << hv(h[2 * k]) * 16 + hv(h[2 * k + 1]);
            }
            cout << "\n";
        } else {
            stringstream ss(line);
            int v[3];
            ss >> v[0] >> v[1] >> v[2];
            bool same = true;
            for (int k = 0; k < 3; k++) if (v[k] / 16 != v[k] % 16) same = false;
            string r = "#";
            for (int k = 0; k < 3; k++) {
                r += DIG[v[k] / 16];
                if (!same) r += DIG[v[k] % 16];
            }
            cout << r << "\n";
        }
    }
}
