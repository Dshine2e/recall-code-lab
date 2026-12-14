#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    // best[i] = 남은 카드가 i..n-1 일 때 차례인 사람의 (내 점수 - 상대 점수) 최댓값
    // 가져간 합 - best[i+j] 를 j = 1..k 에 대해 최대로: 접두 합 P 로 P[i+j] - best[i+j] 의 최댓값을 multiset 으로 관리
    vector<long long> P(n + 1, 0), best(n + 1, 0);
    for (int i = 0; i < n; i++) P[i + 1] = P[i] + a[i];
    multiset<long long> win;
    win.insert(P[n] - best[n]);
    for (int i = n - 1; i >= 0; i--) {
        if (i + k + 1 <= n) win.erase(win.find(P[i + k + 1] - best[i + k + 1]));
        best[i] = *win.rbegin() - P[i];
        win.insert(P[i] - best[i]);
    }
    long long total = P[n];
    long long first = (total + best[0]) / 2;
    cout << first << ' ' << total - first << '\n';
    return 0;
}
