#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, k;
    cin >> n >> k;
    vector<string> m(n);
    for (auto &s : m) cin >> s;
    vector<string> passed;
    vector<int> blocked;
    for (int i = 0; i < n; i++) {
        bool dup = false;
        for (int j = max(0, i - k); j < i; j++)
            if (m[j] == m[i]) dup = true;
        if (dup) blocked.push_back(i + 1);
        else passed.push_back(m[i]);
    }
    cout << passed.size() << '\n';
    for (auto &s : passed) cout << s << '\n';
    if (blocked.empty()) cout << 0 << '\n';
    else {
        for (size_t i = 0; i < blocked.size(); i++) cout << (i ? " " : "") << blocked[i];
        cout << '\n';
    }
    return 0;
}
