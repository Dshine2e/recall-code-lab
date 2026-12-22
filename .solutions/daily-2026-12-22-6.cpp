#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<long long> a(n), w(n);
    for (int i = 0; i < n; i++) cin >> a[i] >> w[i];
    vector<int> ans(n, 0);
    // 줄은 배열 + 앞 포인터로 흉내 낸다: 도착 순서가 곧 줄 순서
    int head = 0, tail = 0;  // [head, tail) 가 줄에 선 손님
    int served = 0;
    for (int j = 1; j <= m; j++) {
        long long b;
        int c;
        cin >> b >> c;
        while (tail < n && a[tail] <= b) tail++;
        while (c > 0 && head < tail) {
            int i = head++;
            if (a[i] + w[i] < b) continue;  // 이미 떠남
            ans[i] = j;
            c--;
            served++;
        }
    }
    cout << served << "\n";
    for (int i = 0; i < n; i++) cout << ans[i] << (i + 1 < n ? ' ' : '\n');
    return 0;
}
