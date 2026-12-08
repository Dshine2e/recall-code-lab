#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    deque<long long> dq;
    for (int i = 0; i < n; i++) {
        long long x;
        cin >> x;
        dq.push_back(x);
    }
    bool rev = false;
    vector<long long> rode;
    while (q--) {
        string cmd;
        cin >> cmd;
        if (cmd == "SWAP") {
            rev = !rev;
        } else if (cmd == "RIDE") {
            if (dq.empty()) continue;
            if (rev) { rode.push_back(dq.back()); dq.pop_back(); }
            else { rode.push_back(dq.front()); dq.pop_front(); }
        } else if (cmd == "QUIT") {
            if (dq.empty()) continue;
            if (rev) dq.pop_front();
            else dq.pop_back();
        } else {
            long long x;
            cin >> x;
            bool back = (cmd == "JOIN");
            if (rev) back = !back;
            if (back) dq.push_back(x);
            else dq.push_front(x);
        }
    }
    string out;
    if (rode.empty()) out += "NONE";
    for (size_t i = 0; i < rode.size(); i++) {
        if (i) out += ' ';
        out += to_string(rode[i]);
    }
    out += '\n';
    vector<long long> rest(dq.begin(), dq.end());
    if (rev) reverse(rest.begin(), rest.end());
    if (rest.empty()) out += "EMPTY";
    for (size_t i = 0; i < rest.size(); i++) {
        if (i) out += ' ';
        out += to_string(rest[i]);
    }
    out += '\n';
    cout << out;
    return 0;
}
