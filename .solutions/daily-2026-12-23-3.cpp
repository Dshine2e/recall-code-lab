#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    cin >> n;
    vector<pair<int,int>> v(n);
    for (int i = 0; i < n; i++) { cin >> v[i].first; v[i].second = i + 1; }
    vector<int> h(n + 1);
    for (auto &p : v) h[p.second] = p.first;
    sort(v.begin(), v.end());
    vector<int> line(n);
    int lo = 0, hi = n - 1;
    for (int k = 0; k < n; k++) {
        if (k % 2 == 0) line[lo++] = v[k].second;
        else line[hi--] = v[k].second;
    }
    for (int i = 0; i < n; i++) cout << line[i] << (i + 1 < n ? " " : "\n");
    int gap = 0;
    for (int i = 0; i + 1 < n; i++) gap = max(gap, abs(h[line[i]] - h[line[i + 1]]));
    cout << gap << "\n";
}
