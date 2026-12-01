#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<long long> a(n);
    long long s = 0, c = 0;
    for (auto &x : a) {
        cin >> x;
        if (x != -1) { s += x; c++; }
    }
    if (c == 0) {
        cout << 0 << "\n-\n";
        return 0;
    }
    vector<int> picked;
    for (int i = 0; i < n; i++)
        if (a[i] != -1 && a[i] * c >= s) picked.push_back(i + 1);
    cout << picked.size() << '\n';
    for (size_t i = 0; i < picked.size(); i++) cout << picked[i] << (i + 1 < picked.size() ? ' ' : '\n');
    return 0;
}
