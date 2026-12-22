#include <bits/stdc++.h>
using namespace std;

// 올바르면 초 단위 합, 아니면 -1
long long parseDur(const string &s) {
    const string units = "dhms";
    const long long mul[4] = {86400, 3600, 60, 1};
    int last = -1;  // 직전에 쓴 단위 위치
    size_t i = 0;
    long long total = 0;
    if (s.empty()) return -1;
    while (i < s.size()) {
        size_t j = i;
        while (j < s.size() && isdigit((unsigned char)s[j])) j++;
        if (j == i || j == s.size()) return -1;          // 숫자가 없거나 단위가 없음
        string num = s.substr(i, j - i);
        if (num.size() > 1 && num[0] == '0') return -1;  // 앞자리 0
        if (num.size() > 7) return -1;
        long long v = stoll(num);
        if (v > 1000000) return -1;
        size_t u = units.find(s[j]);
        if (u == string::npos || (int)u <= last) return -1;
        last = (int)u;
        total += v * mul[u];
        i = j + 1;
    }
    return total;
}

string fmt(long long t) {
    if (t == 0) return "0s";
    const long long mul[4] = {86400, 3600, 60, 1};
    const char *u = "dhms";
    string r;
    for (int k = 0; k < 4; k++) {
        long long q = t / mul[k];
        t %= mul[k];
        if (q) r += to_string(q) + u[k];
    }
    return r;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    int bad = 0;
    unordered_map<string, long long> tot;
    for (int i = 0; i < n; i++) {
        string name, dur;
        cin >> name >> dur;
        long long v = parseDur(dur);
        if (v < 0) bad++;
        else tot[name] += v;
    }
    vector<pair<long long, string>> v;
    for (auto &p : tot) v.push_back({-p.second, p.first});
    sort(v.begin(), v.end());
    string out = to_string(bad) + "\n";
    for (auto &p : v) out += p.second + " " + fmt(-p.first) + "\n";
    cout << out;
    return 0;
}
