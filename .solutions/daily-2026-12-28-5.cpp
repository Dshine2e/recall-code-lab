#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    deque<long long> dq;
    for (int i = 0; i < n; i++) { long long x; cin >> x; dq.push_back(x); }
    bool rev = false;
    string out;
    for (int i = 0; i < q; i++) {
        string c;
        cin >> c;
        if (c == "L" || c == "R") {
            long long x;
            cin >> x;
            bool front = (c == "L") ^ rev;
            if (front) dq.push_front(x); else dq.push_back(x);
        } else if (c == "TL" || c == "TR") {
            if (dq.empty()) { out += "EMPTY\n"; continue; }
            bool front = (c == "TL") ^ rev;
            long long v;
            if (front) { v = dq.front(); dq.pop_front(); }
            else { v = dq.back(); dq.pop_back(); }
            out += to_string(v) + "\n";
        } else if (c == "FLIP") {
            rev = !rev;
        } else {
            if (dq.empty()) continue;
            if (!rev) { dq.push_back(dq.front()); dq.pop_front(); }
            else { dq.push_front(dq.back()); dq.pop_back(); }
        }
    }
    out += to_string(dq.size()) + "\n";
    if (!dq.empty()) {
        vector<long long> v(dq.begin(), dq.end());
        if (rev) reverse(v.begin(), v.end());
        for (size_t i = 0; i < v.size(); i++) {
            out += to_string(v[i]);
            out += (i + 1 == v.size()) ? "\n" : " ";
        }
    }
    cout << out;
    return 0;
}
