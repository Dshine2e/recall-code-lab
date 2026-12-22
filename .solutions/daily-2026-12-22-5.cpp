#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> q;
    // 정렬된 multiset 과 가운데 원소를 가리키는 반복자를 함께 움직인다
    multiset<long long> s;
    multiset<long long>::iterator mid;
    string out;
    for (int i = 0; i < q; i++) {
        int t;
        cin >> t;
        if (t == 1) {
            long long x;
            cin >> x;
            size_t before = s.size();
            if (before == 0) {
                mid = s.insert(x);
                continue;
            }
            s.insert(x);  // 같은 값은 뒤쪽에 들어가므로 x >= *mid 이면 mid 오른쪽
            size_t k = before + 1;
            bool left = x < *mid;
            // 가운데 = (k+1)/2 번째(1-based)
            if (k % 2 == 0) {  // 크기가 홀수→짝수: 가운데 순번은 그대로
                if (left) --mid;
            } else {           // 짝수→홀수: 가운데 순번이 하나 늘어남
                if (!left) ++mid;
            }
        } else {
            if (s.empty()) {
                out += "-1\n";
                continue;
            }
            out += to_string(*mid) + "\n";
            if (t == 2) {
                size_t k = s.size();
                auto nxt = next(mid), prv = mid;
                bool hasPrev = mid != s.begin();
                if (hasPrev) --prv;
                s.erase(mid);
                if (k == 1) continue;
                // 새 크기 k-1, 새 가운데 = k/2 번째
                if (k % 2 == 1) mid = prv;  // 홀수 k: 가운데 순번 (k+1)/2 → (k-1+1)/2 = k/2 이므로 한 칸 앞
                else mid = nxt;             // 짝수 k: 순번 k/2 그대로, 지운 자리 다음 원소가 그 순번
            }
        }
    }
    cout << out;
    return 0;
}
