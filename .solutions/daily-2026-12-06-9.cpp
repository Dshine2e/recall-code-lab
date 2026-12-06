#include <bits/stdc++.h>
using namespace std;

// 독립 구현: 작은 묶음을 큰 묶음에 통째로 옮겨 붙이며 각 원소의 '대표 기준 무게'를 직접 고친다.
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<int> leader(n + 1);
    vector<long long> pot(n + 1, 0);  // pot[v] = 무게(v) - 무게(leader[v])
    vector<vector<int>> members(n + 1);
    for (int i = 1; i <= n; i++) {
        leader[i] = i;
        members[i] = {i};
    }
    string out;
    for (int k = 0; k < q; k++) {
        int t;
        cin >> t;
        if (t == 1) {
            int a, b;
            long long w;
            cin >> a >> b >> w;
            int la = leader[a], lb = leader[b];
            if (la == lb) {
                out += (pot[b] - pot[a] == w) ? "OK\n" : "CONFLICT\n";
                continue;
            }
            // 무게(lb) - 무게(la) = w + pot[a] - pot[b]
            long long d = w + pot[a] - pot[b];
            if (members[la].size() < members[lb].size()) {
                swap(la, lb);
                d = -d;
            }
            // 이제 lb 묶음을 la 로 옮김: 무게(lb) - 무게(la) = d
            for (int v : members[lb]) {
                pot[v] += d;
                leader[v] = la;
                members[la].push_back(v);
            }
            members[lb].clear();
            members[lb].shrink_to_fit();
            out += "OK\n";
        } else {
            int a, b;
            cin >> a >> b;
            if (leader[a] != leader[b]) out += "UNKNOWN\n";
            else out += to_string(pot[b] - pot[a]) + "\n";
        }
    }
    cout << out;
    return 0;
}
