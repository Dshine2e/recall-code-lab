#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> q;
    unordered_map<long long, string> owner;
    unordered_map<string, int> cnt;
    owner.reserve(1 << 19);
    cnt.reserve(1 << 19);
    string out;
    while (q--) {
        string cmd;
        cin >> cmd;
        if (cmd == "SET") {
            long long k; string v;
            cin >> k >> v;
            auto it = owner.find(k);
            if (it != owner.end()) cnt[it->second]--;
            owner[k] = v;
            cnt[v]++;
        } else if (cmd == "DEL") {
            long long k;
            cin >> k;
            auto it = owner.find(k);
            if (it != owner.end()) { cnt[it->second]--; owner.erase(it); }
        } else if (cmd == "GET") {
            long long k;
            cin >> k;
            auto it = owner.find(k);
            out += (it == owner.end() ? string("EMPTY") : it->second);
            out += '\n';
        } else {
            string v;
            cin >> v;
            auto it = cnt.find(v);
            out += to_string(it == cnt.end() ? 0 : it->second);
            out += '\n';
        }
    }
    cout << out;
    return 0;
}
