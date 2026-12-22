#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<pair<long long, long long>> s(n);
    for (auto &p : s) cin >> p.first >> p.second;
    sort(s.begin(), s.end());
    vector<long long> L, R;
    for (auto &p : s) {
        if (!L.empty() && p.first <= R.back()) R.back() = max(R.back(), p.second);
        else { L.push_back(p.first); R.push_back(p.second); }
    }
    long long total = 0;
    for (size_t i = 0; i < L.size(); i++) total += R[i] - L[i];
    // 질의를 좌표 순으로 정렬해 덩어리 포인터와 함께 훑는다
    vector<long long> x(q);
    for (auto &v : x) cin >> v;
    vector<int> ord(q);
    iota(ord.begin(), ord.end(), 0);
    sort(ord.begin(), ord.end(), [&](int a, int b) { return x[a] < x[b]; });
    vector<string> ans(q);
    size_t k = 0;  // R[k] >= x 인 첫 덩어리
    int m = L.size();
    for (int id : ord) {
        long long v = x[id];
        while ((int)k < m && R[k] < v) k++;
        if ((int)k < m && L[k] <= v) {
            ans[id] = "IN " + to_string(L[k]) + " " + to_string(R[k]);
        } else {
            long long best = LLONG_MAX;
            if ((int)k < m) best = L[k] - v;
            if (k > 0) best = min(best, v - R[k - 1]);
            ans[id] = "OUT " + to_string(best);
        }
    }
    string out = to_string(m) + " " + to_string(total) + "\n";
    for (auto &a : ans) out += a + "\n";
    cout << out;
    return 0;
}
