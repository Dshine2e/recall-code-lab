#include <bits/stdc++.h>
using namespace std;

int n;
vector<int> tree_;

void add(int i, int d) {
    for (; i <= n; i += i & -i) tree_[i] += d;
}

int sum(int i) {
    int s = 0;
    for (; i > 0; i -= i & -i) s += tree_[i];
    return s;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n;
    vector<int> a(n + 1);
    for (int i = 1; i <= n; i++) cin >> a[i];
    int q;
    cin >> q;
    vector<vector<pair<int, int>>> byR(n + 1);
    for (int k = 0; k < q; k++) {
        int l, r;
        cin >> l >> r;
        byR[r].push_back({l, k});
    }
    tree_.assign(n + 1, 0);
    unordered_map<int, int> last;
    last.reserve(n * 2);
    vector<int> ans(q);
    for (int i = 1; i <= n; i++) {
        auto it = last.find(a[i]);
        if (it != last.end()) add(it->second, -1);
        last[a[i]] = i;
        add(i, 1);
        for (auto [l, k] : byR[i]) ans[k] = sum(i) - sum(l - 1);
    }
    string out;
    for (int k = 0; k < q; k++) out += to_string(ans[k]) + "\n";
    cout << out;
    return 0;
}
