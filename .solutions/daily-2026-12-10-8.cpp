#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    if (scanf("%d", &n) != 1) return 0;
    vector<long long> l(n), r(n), xs;
    for (int i = 0; i < n; i++) {
        if (scanf("%lld %lld", &l[i], &r[i]) != 2) return 0;
        xs.push_back(l[i]); xs.push_back(r[i]);
    }
    sort(xs.begin(), xs.end());
    xs.erase(unique(xs.begin(), xs.end()), xs.end());
    int m = xs.size();
    vector<vector<int>> startAt(m);
    vector<int> endIdx(n);
    for (int i = 0; i < n; i++) {
        int a = lower_bound(xs.begin(), xs.end(), l[i]) - xs.begin();
        endIdx[i] = lower_bound(xs.begin(), xs.end(), r[i]) - xs.begin();
        startAt[a].push_back(i);
    }
    // 조각마다 덮고 있는 작업 중 번호가 가장 큰 것을 최대 힙(지연 삭제)으로 찾는다
    priority_queue<int> pq;
    vector<long long> ans(n, 0);
    for (int j = 0; j + 1 < m; j++) {
        for (int i : startAt[j]) pq.push(i);
        while (!pq.empty() && endIdx[pq.top()] <= j) pq.pop();
        if (!pq.empty()) ans[pq.top()] += xs[j + 1] - xs[j];
    }
    string out;
    for (int i = 0; i < n; i++) { out += to_string(ans[i]); out += '\n'; }
    fwrite(out.data(), 1, out.size(), stdout);
}
