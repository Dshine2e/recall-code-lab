#include <bits/stdc++.h>
using namespace std;

int main() {
    int m;
    cin >> m;
    vector<string> names(m);
    map<string, int> idx;
    for (int i = 0; i < m; i++) {
        cin >> names[i];
        idx[names[i]] = i;
    }
    int n;
    cin >> n;
    vector<int> cnt(m, 0);
    int invalid = 0;
    for (int i = 0; i < n; i++) {
        string v;
        cin >> v;
        auto it = idx.find(v);
        if (it == idx.end()) invalid++;
        else cnt[it->second]++;
    }
    int best = 0, ways = 0, who = -1;
    for (int i = 0; i < m; i++) {
        if (cnt[i] > best) { best = cnt[i]; ways = 1; who = i; }
        else if (cnt[i] == best) ways++;
    }
    for (int i = 0; i < m; i++) cout << names[i] << ' ' << cnt[i] << '\n';
    cout << invalid << '\n';
    if (best == 0) cout << "NONE\n";
    else if (ways > 1) cout << "TIE\n";
    else cout << names[who] << '\n';
    return 0;
}
