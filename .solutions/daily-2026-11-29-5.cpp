#include <bits/stdc++.h>
using namespace std;
int main() {
    int q;
    if (scanf("%d", &q) != 1) return 0;
    string text;
    vector<pair<int, char>> hist, redo;
    char op[4], c[4];
    while (q--) {
        scanf("%s", op);
        if (op[0] == 'T') {
            scanf("%s", c);
            text.push_back(c[0]);
            hist.push_back({0, c[0]});
            redo.clear();
        } else if (op[0] == 'B') {
            if (!text.empty()) {
                hist.push_back({1, text.back()});
                text.pop_back();
                redo.clear();
            }
        } else if (op[0] == 'U') {
            if (!hist.empty()) {
                auto e = hist.back(); hist.pop_back();
                if (e.first == 0) text.pop_back(); else text.push_back(e.second);
                redo.push_back(e);
            }
        } else {
            if (!redo.empty()) {
                auto e = redo.back(); redo.pop_back();
                if (e.first == 0) text.push_back(e.second); else text.pop_back();
                hist.push_back(e);
            }
        }
    }
    puts(text.empty() ? "EMPTY" : text.c_str());
}
