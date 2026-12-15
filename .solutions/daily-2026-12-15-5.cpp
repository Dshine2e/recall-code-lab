#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> h(n);
    for (auto& x : h) cin >> x;
    vector<int> ans(n, -1);
    // 뒤에서부터 두 바퀴: 스택에는 오른쪽(시계 방향) 후보 위치를 높이가 엄격히 줄어들게 유지
    vector<int> st;
    for (int j = 2 * n - 1; j >= 0; j--) {
        long long x = h[j % n];
        while (!st.empty() && h[st.back() % n] <= x) st.pop_back();
        if (j < n && !st.empty()) ans[j] = st.back() - j;
        st.push_back(j);
    }
    for (int i = 0; i < n; i++) cout << ans[i] << (i + 1 < n ? ' ' : '\n');
    return 0;
}
