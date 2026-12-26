#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    int e; long long w, q;
    cin >> e >> w >> q;
    queue<pair<long long,int>> P, T;
    vector<int> ride;
    int nt = 0, used = 0;
    for (int k = 0; k < e; k++) {
        char c; long long t; cin >> c >> t;
        if (c == 'P') {
            ride.push_back(0);
            int id = ride.size();
            while (!T.empty() && T.front().first + q < t) T.pop();
            if (!T.empty()) { ride[id - 1] = T.front().second; T.pop(); used++; }
            else P.push({t, id});
        } else {
            nt++;
            while (!P.empty() && P.front().first + w < t) P.pop();
            if (!P.empty()) { ride[P.front().second - 1] = nt; P.pop(); used++; }
            else T.push({t, nt});
        }
    }
    string out;
    for (int x : ride) { out += to_string(x); out += '\n'; }
    out += to_string(nt - used); out += '\n';
    cout << out;
}
