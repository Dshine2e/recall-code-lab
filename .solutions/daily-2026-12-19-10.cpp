#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

// 모든 구간의 최댓값 합. 최솟값 합은 값에 -1 을 곱해 이 함수로 구한다.
ll sumOfMax(const vector<ll>& v) {
    int n = v.size();
    // 원소를 오른쪽 끝으로 추가할 때마다, 그 끝으로 끝나는 모든 구간의 최댓값 합 cur 를 고친다.
    // 스택에는 (값, 그 값이 최댓값인 시작 위치 개수) 를 단조 감소로 둔다.
    vector<pair<ll, ll>> st;
    ll cur = 0, total = 0;
    for (int i = 0; i < n; i++) {
        ll cnt = 1;
        while (!st.empty() && st.back().first <= v[i]) {
            cur -= st.back().first * st.back().second;
            cnt += st.back().second;
            st.pop_back();
        }
        st.push_back({v[i], cnt});
        cur += v[i] * cnt;
        total += cur;
    }
    return total;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> a(n), b(n);
    for (int i = 0; i < n; i++) {
        cin >> a[i];
        b[i] = -a[i];
    }
    ll smax = sumOfMax(a);
    ll smin = -sumOfMax(b);
    cout << smax << '\n' << smin << '\n' << smax - smin << '\n';
}
