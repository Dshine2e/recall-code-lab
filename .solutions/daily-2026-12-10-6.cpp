#include <bits/stdc++.h>
using namespace std;
const long long MOD = 1000000007LL;
int main() {
    string s;
    cin >> s;
    // 가장 안쪽의 빈 상자마다, 그것을 감싼 상자들의 배수를 모두 곱한 값을 더한다.
    vector<char> st;
    vector<long long> prod = {1};
    long long ans = 0;
    for (size_t i = 0; i < s.size(); i++) {
        char c = s[i];
        if (c == '(' || c == '[') {
            st.push_back(c);
            prod.push_back(prod.back() * (c == '(' ? 2 : 3) % MOD);
        } else {
            char want = (c == ')') ? '(' : '[';
            if (st.empty() || st.back() != want) { cout << -1 << '\n'; return 0; }
            st.pop_back();
            prod.pop_back();
            if (i > 0 && s[i - 1] == want) ans = (ans + prod.back()) % MOD;
        }
    }
    if (!st.empty()) { cout << -1 << '\n'; return 0; }
    cout << ans << '\n';
}
