#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> q;
    vector<string> st;
    size_t deepest = 0;
    long long ignored = 0;
    string cmd, path;
    for (int k = 0; k < q; k++) {
        cin >> cmd >> path;
        if (path[0] == '/') st.clear();
        size_t i = 0;
        while (i <= path.size()) {
            size_t j = path.find('/', i);
            if (j == string::npos) j = path.size();
            string part = path.substr(i, j - i);
            i = j + 1;
            if (part.empty() || part == ".") continue;
            if (part == "..") {
                if (!st.empty()) st.pop_back();
                else ignored++;
            } else {
                st.push_back(part);
            }
        }
        deepest = max(deepest, st.size());
    }
    string out;
    for (auto &s : st) { out += '/'; out += s; }
    if (out.empty()) out = "/";
    cout << out << '\n' << deepest << ' ' << ignored << '\n';
}
