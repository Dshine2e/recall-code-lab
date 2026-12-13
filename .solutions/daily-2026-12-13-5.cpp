#include <bits/stdc++.h>
using namespace std;

deque<int> L, R;  // L 은 앞쪽 n/2 명, R 은 나머지

void fix() {
    while (L.size() > R.size()) { R.push_front(L.back()); L.pop_back(); }
    while (R.size() > L.size() + 1) { L.push_back(R.front()); R.pop_front(); }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> q;
    string out;
    while (q--) {
        int c;
        cin >> c;
        if (c <= 3) {
            int x;
            cin >> x;
            if (c == 1) L.push_front(x);
            else if (c == 2) R.push_front(x);
            else R.push_back(x);
            fix();
            continue;
        }
        if (L.empty() && R.empty()) { out += "-1\n"; continue; }
        int v;
        if (c == 4) {
            if (!L.empty()) { v = L.front(); L.pop_front(); }
            else { v = R.front(); R.pop_front(); }
        } else if (c == 5) {
            if (L.size() == R.size()) { v = L.back(); L.pop_back(); }
            else { v = R.front(); R.pop_front(); }
        } else {
            v = R.back(); R.pop_back();
        }
        fix();
        out += to_string(v) + '\n';
    }
    out += to_string(L.size() + R.size()) + '\n';
    bool first = true;
    for (int v : L) { out += (first ? "" : " ") + to_string(v); first = false; }
    for (int v : R) { out += (first ? "" : " ") + to_string(v); first = false; }
    if (!first) out += '\n';
    cout << out;
    return 0;
}
