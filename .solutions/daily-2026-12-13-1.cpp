#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    int score[3] = {0, 0, 0};
    for (int r = 0; r < n; r++) {
        string h;
        cin >> h;
        bool hasR = false, hasS = false, hasP = false;
        for (char c : h) {
            if (c == 'R') hasR = true;
            else if (c == 'S') hasS = true;
            else hasP = true;
        }
        int kinds = hasR + hasS + hasP;
        if (kinds != 2) {
            cout << 0 << '\n';
            continue;
        }
        char win;
        if (!hasP) win = 'R';        // R, S
        else if (!hasR) win = 'S';   // S, P
        else win = 'P';              // P, R
        vector<int> w;
        for (int j = 0; j < 3; j++)
            if (h[j] == win) { w.push_back(j + 1); score[j]++; }
        for (size_t k = 0; k < w.size(); k++) cout << (k ? " " : "") << w[k];
        cout << '\n';
    }
    cout << score[0] << ' ' << score[1] << ' ' << score[2] << '\n';
    return 0;
}
