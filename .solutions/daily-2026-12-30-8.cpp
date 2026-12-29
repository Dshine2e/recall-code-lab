#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int m, l;
    cin >> m >> l;
    map<vector<int>, pair<int, int>> groups;  // 꼴 -> (학생 수, 가장 작은 번호)
    vector<long long> row(l), vals;
    vector<int> key(l);
    for (int s = 1; s <= m; s++) {
        for (auto &x : row) cin >> x;
        vals = row;
        sort(vals.begin(), vals.end());
        vals.erase(unique(vals.begin(), vals.end()), vals.end());
        for (int k = 0; k < l; k++)
            key[k] = lower_bound(vals.begin(), vals.end(), row[k]) - vals.begin();
        auto it = groups.find(key);
        if (it == groups.end()) groups[key] = {1, s};
        else it->second.first++;
    }
    int bestSize = 0, bestId = 0;
    for (auto &kv : groups) {
        auto [size, first] = kv.second;
        if (size > bestSize || (size == bestSize && first < bestId)) {
            bestSize = size;
            bestId = first;
        }
    }
    cout << groups.size() << "\n" << bestSize << " " << bestId << "\n";
    return 0;
}
