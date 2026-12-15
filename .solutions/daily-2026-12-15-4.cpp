#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long endT;
    cin >> n >> endT;
    unordered_map<string, long long> start, total;
    start.reserve(n * 2); total.reserve(n * 2);
    for (int i = 0; i < n; i++) {
        long long t; string who, kind;
        cin >> t >> who >> kind;
        if (kind == "OUT") {
            start[who] = t;
            total.emplace(who, 0);
        } else {
            auto it = start.find(who);
            total[who] += t - it->second;
            start.erase(it);
        }
    }
    for (auto& [who, t] : start) total[who] += endT - t;
    string bestWho; long long bestT = -1;
    for (auto& [who, t] : total) {
        if (t > bestT || (t == bestT && who < bestWho)) { bestT = t; bestWho = who; }
    }
    cout << total.size() << ' ' << start.size() << '\n' << bestWho << ' ' << bestT << '\n';
    return 0;
}
