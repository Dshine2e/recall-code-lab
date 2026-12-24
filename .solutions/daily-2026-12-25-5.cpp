#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> p(n);
    for (auto& x : p) cin >> x;
    // 왼쪽에서 처음으로 오늘보다 비싼 날 (없으면 -1)
    vector<int> left(n);
    vector<int> st;
    for (int i = 0; i < n; i++) {
        while (!st.empty() && p[st.back()] <= p[i]) st.pop_back();
        left[i] = st.empty() ? -1 : st.back();
        st.push_back(i);
    }
    // 구간 최솟값용 희소 표
    int LOG = 1;
    while ((1 << LOG) <= n) LOG++;
    vector<vector<long long>> sp(LOG, vector<long long>(n));
    sp[0] = p;
    for (int k = 1; k < LOG; k++)
        for (int i = 0; i + (1 << k) <= n; i++)
            sp[k][i] = min(sp[k - 1][i], sp[k - 1][i + (1 << (k - 1))]);
    string out;
    for (int i = 0; i < n; i++) {
        int l = left[i] + 1, r = i;
        int len = r - l + 1;
        int k = 31 - __builtin_clz(len);
        long long mn = min(sp[k][l], sp[k][r - (1 << k) + 1]);
        out += to_string(len) + " " + to_string(p[i] - mn) + "\n";
    }
    cout << out;
    return 0;
}
