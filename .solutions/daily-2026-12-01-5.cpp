#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long L, p;
    cin >> n >> L >> p;
    vector<pair<long long, long long>> st(n);
    for (auto &s : st) cin >> s.first >> s.second;
    sort(st.begin(), st.end());
    priority_queue<long long> pq;
    long long reach = p;
    int stops = 0, idx = 0;
    while (reach < L) {
        while (idx < n && st[idx].first <= reach) pq.push(st[idx++].second);
        if (pq.empty()) { cout << -1 << '\n'; return 0; }
        reach += pq.top();
        pq.pop();
        stops++;
    }
    cout << stops << '\n';
    return 0;
}
