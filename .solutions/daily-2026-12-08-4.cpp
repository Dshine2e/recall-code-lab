#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    unordered_set<string> used;
    unordered_map<string, int> nxt;
    used.reserve(n * 2 + 10);
    nxt.reserve(n * 2 + 10);
    string out;
    for (int i = 0; i < n; i++) {
        string s;
        cin >> s;
        if (!used.count(s)) {
            used.insert(s);
            out += s;
            out += '\n';
            continue;
        }
        int k = 1;
        auto it = nxt.find(s);
        if (it != nxt.end()) k = it->second;
        while (used.count(s + to_string(k))) k++;
        string name = s + to_string(k);
        nxt[s] = k + 1;
        used.insert(name);
        out += name;
        out += '\n';
    }
    cout << out;
    return 0;
}
