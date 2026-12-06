#include <bits/stdc++.h>
using namespace std;

int main() {
    int s, n;
    cin >> s >> n;
    // lastPos[v] = 값 v 가 (직전 항을 제외하고) 마지막으로 나온 위치
    map<int, int> lastPos;
    vector<int> a(n);
    a[0] = s;
    for (int i = 1; i < n; i++) {
        int prev = a[i - 1];
        auto it = lastPos.find(prev);
        a[i] = (it == lastPos.end()) ? 0 : (i - 1) - it->second;
        lastPos[prev] = i - 1;
    }
    int zeros = 0, mx = 0;
    for (int v : a) {
        if (v == 0) zeros++;
        mx = max(mx, v);
    }
    cout << a[n - 1] << "\n" << zeros << " " << mx << "\n";
    return 0;
}
