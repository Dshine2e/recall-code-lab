#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

vector<pair<ll, ll>> sums(const vector<pair<ll, ll>>& it) {
    vector<pair<ll, ll>> r = {{0, 0}};
    for (auto [w, v] : it) {
        size_t sz = r.size();
        for (size_t i = 0; i < sz; i++) r.push_back({r[i].first + w, r[i].second + v});
    }
    return r;
}

int main() {
    int n;
    ll cap;
    cin >> n >> cap;
    vector<pair<ll, ll>> items(n);
    for (auto& [w, v] : items) cin >> w >> v;
    vector<pair<ll, ll>> left(items.begin(), items.begin() + n / 2), right(items.begin() + n / 2, items.end());
    auto A = sums(left), B = sums(right);
    sort(A.begin(), A.end());  // 무게 오름차순
    sort(B.begin(), B.end());
    // B 의 앞부분 최대 가치
    vector<ll> best(B.size());
    for (size_t i = 0; i < B.size(); i++) best[i] = max(i ? best[i - 1] : LLONG_MIN, B[i].second);
    // A 는 무게가 커지는 순서, B 쪽 한계는 작아지는 순서 → 포인터를 뒤로만 옮긴다
    ll ans = 0;
    long long j = (long long)B.size() - 1;
    for (auto [w, v] : A) {
        if (w > cap) break;
        while (j >= 0 && B[j].first > cap - w) j--;
        if (j < 0) break;
        ans = max(ans, v + best[j]);
    }
    cout << ans << '\n';
    return 0;
}
