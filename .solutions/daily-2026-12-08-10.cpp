#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

// 오른쪽에서 왼쪽으로 훑으며 각 사람이 오른쪽에서 볼 수 있는 사람 수
vector<int> rightCounts(const vector<int>& h) {
    int n = h.size();
    vector<int> res(n);
    vector<pair<int, int>> st;  // (키, 같은 키로 이어진 사람 수)
    for (int i = n - 1; i >= 0; i--) {
        int cnt = 0;
        while (!st.empty() && st.back().first < h[i]) {
            cnt += st.back().second;
            st.pop_back();
        }
        int same = 0;
        if (!st.empty() && st.back().first == h[i]) {
            same = st.back().second;
            cnt += same;
            st.pop_back();
        }
        if (!st.empty()) cnt++;
        st.push_back({h[i], same + 1});
        res[i] = cnt;
    }
    return res;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> h(n);
    for (auto& x : h) cin >> x;
    vector<int> r = rightCounts(h);
    vector<int> rh(h.rbegin(), h.rend());
    vector<int> l = rightCounts(rh);
    reverse(l.begin(), l.end());
    ll total = 0;
    for (int x : r) total += x;
    string out = to_string(total) + "\n";
    for (int i = 0; i < n; i++) {
        if (i) out += ' ';
        out += to_string(l[i] + r[i]);
    }
    out += '\n';
    cout << out;
    return 0;
}
