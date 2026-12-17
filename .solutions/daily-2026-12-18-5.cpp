#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<long long> a(n);
    for (auto& x : a) cin >> x;
    deque<int> mx, mn;
    long long bestHi = -1, bestLo = LLONG_MAX;
    int posHi = 0, posLo = 0;
    for (int i = 0; i < n; i++) {
        while (!mx.empty() && a[mx.back()] <= a[i]) mx.pop_back();
        mx.push_back(i);
        while (!mn.empty() && a[mn.back()] >= a[i]) mn.pop_back();
        mn.push_back(i);
        int start = i - k + 1;
        if (mx.front() < start) mx.pop_front();
        if (mn.front() < start) mn.pop_front();
        if (start >= 0) {
            long long d = a[mx.front()] - a[mn.front()];
            if (d > bestHi) { bestHi = d; posHi = start + 1; }
            if (d < bestLo) { bestLo = d; posLo = start + 1; }
        }
    }
    cout << bestHi << " " << posHi << "\n" << bestLo << " " << posLo << "\n";
    return 0;
}
