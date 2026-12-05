#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<long long> a(n);
    for (auto &v : a) cin >> v;
    // 값을 정렬 순위로 바꿔 배열로 개수 세기
    vector<long long> s = a;
    sort(s.begin(), s.end());
    s.erase(unique(s.begin(), s.end()), s.end());
    vector<int> id(n);
    for (int i = 0; i < n; i++) id[i] = lower_bound(s.begin(), s.end(), a[i]) - s.begin();
    vector<int> cnt(s.size(), 0);
    int kinds = 0, best = -1, start = 0;
    for (int i = 0; i < n; i++) {
        if (cnt[id[i]]++ == 0) kinds++;
        if (i - k >= 0 && --cnt[id[i - k]] == 0) kinds--;
        if (i >= k - 1 && kinds > best) {
            best = kinds;
            start = i - k + 2;
        }
    }
    cout << best << ' ' << start << '\n';
}
