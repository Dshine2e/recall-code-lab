#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> p(n);
    for (auto& x : p) cin >> x;
    stack<int> st;
    int nextCar = 1;
    size_t best = 0;
    for (int k = 0; k < n; k++) {
        int want = p[k];
        if (!st.empty() && st.top() == want) {
            st.pop();
            continue;
        }
        if (want < nextCar) {          // 이미 들어와 있는데 맨 위가 아님
            cout << "NO\n" << k + 1 << '\n';
            return 0;
        }
        while (nextCar < want) st.push(nextCar++);
        nextCar++;                      // want 는 들어오자마자 바로 나간다
        best = max(best, st.size() + 1);
    }
    cout << "YES\n" << best << '\n';
    return 0;
}
