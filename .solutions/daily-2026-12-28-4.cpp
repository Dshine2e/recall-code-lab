#include <bits/stdc++.h>
using namespace std;

static bool isLower(char c) { return c >= 'a' && c <= 'z'; }
static bool isDig(char c) { return c >= '0' && c <= '9'; }

// 올바르면 true, path 와 qty 를 채운다
bool parseLine(const string &s, string &path, long long &qty) {
    size_t q = s.find('?');
    path = (q == string::npos) ? s : s.substr(0, q);
    if (path.empty() || path[0] != '/') return false;
    for (char c : path) if (!isLower(c) && c != '/') return false;
    qty = 1;
    if (q == string::npos) return true;
    string rest = s.substr(q + 1);
    size_t start = 0;
    while (true) {
        size_t amp = rest.find('&', start);
        string piece = rest.substr(start, amp == string::npos ? string::npos : amp - start);
        size_t eq = piece.find('=');
        if (eq == string::npos || piece.find('=', eq + 1) != string::npos) return false;
        string name = piece.substr(0, eq), value = piece.substr(eq + 1);
        if (name.empty()) return false;
        for (char c : name) if (!isLower(c)) return false;
        if (value.empty() || value.size() > 9) return false;
        for (char c : value) if (!isDig(c)) return false;
        if (name == "qty") qty = stoll(value);
        if (amp == string::npos) break;
        start = amp + 1;
    }
    return true;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    int bad = 0;
    map<string, pair<long long, long long>> agg;
    for (int i = 0; i < n; i++) {
        string s, path;
        cin >> s;
        long long qty;
        if (!parseLine(s, path, qty)) { bad++; continue; }
        auto &e = agg[path];
        e.first++;
        e.second += qty;
    }
    cout << bad << "\n";
    for (auto &kv : agg) cout << kv.first << " " << kv.second.first << " " << kv.second.second << "\n";
    return 0;
}
