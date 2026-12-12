#include <bits/stdc++.h>
using namespace std;

struct Team {
    int group, pri;      // group 0: 순서표에 있음(pri = 순서), 1: 없음
    string genre, name, t;
    int votes;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int k;
    cin >> k;
    unordered_map<string, int> rank;
    for (int i = 0; i < k; i++) {
        string g;
        cin >> g;
        rank[g] = i;
    }
    int n;
    cin >> n;
    vector<Team> a(n);
    for (auto &x : a) {
        cin >> x.name >> x.genre >> x.votes >> x.t;
        auto it = rank.find(x.genre);
        if (it != rank.end()) { x.group = 0; x.pri = it->second; }
        else { x.group = 1; x.pri = 0; }
    }
    sort(a.begin(), a.end(), [](const Team &p, const Team &q) {
        if (p.group != q.group) return p.group < q.group;
        if (p.group == 0) {
            if (p.pri != q.pri) return p.pri < q.pri;
        } else if (p.genre != q.genre) {
            return p.genre < q.genre;
        }
        if (p.votes != q.votes) return p.votes > q.votes;
        if (p.t != q.t) return p.t < q.t;
        return p.name < q.name;
    });
    string out;
    for (auto &x : a) { out += x.name; out += '\n'; }
    cout << out;
    return 0;
}
