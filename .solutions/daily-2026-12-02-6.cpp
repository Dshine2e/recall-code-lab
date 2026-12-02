#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    deque<long long> d;
    int left = 0;
    for (int i = 0; i < n; i++) {
        long long x;
        cin >> x;
        if (!d.empty() && x < d.front()) { d.push_front(x); left++; }
        else d.push_back(x);
    }
    cout << left << '\n';
    for (size_t i = 0; i < d.size(); i++) cout << (i ? " " : "") << d[i];
    cout << '\n';
    return 0;
}
