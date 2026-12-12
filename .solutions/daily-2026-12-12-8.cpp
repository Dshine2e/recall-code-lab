#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> a(n);
    for (auto &x : a) cin >> x;
    vector<int> L(n, 1), R(n, 1);
    for (int i = 1; i < n; i++)
        if (a[i] > a[i - 1]) L[i] = L[i - 1] + 1;
    for (int i = n - 2; i >= 0; i--)  // int 라서 n = 1 이어도 안전
        if (a[i] > a[i + 1]) R[i] = R[i + 1] + 1;
    long long total = 0;
    int top = 0;
    for (int i = 0; i < n; i++) {
        int v = max(L[i], R[i]);
        total += v;
        top = max(top, v);
    }
    cout << total << " " << top << "\n";
    return 0;
}
