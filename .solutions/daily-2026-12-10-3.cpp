#include <bits/stdc++.h>
using namespace std;
int main() {
    int n, k;
    cin >> n >> k;
    vector<string> order;
    map<string, set<int>> days;
    map<string, int> total;
    for (int i = 0; i < n; i++) {
        string name; int d;
        cin >> name >> d;
        if (!total.count(name)) order.push_back(name);
        days[name].insert(d);
        total[name]++;
    }
    int good = 0;
    for (auto &s : order) {
        int c = days[s].size();
        cout << s << ' ' << c << ' ' << total[s] - c << '\n';
        if (c >= k) good++;
    }
    cout << good << '\n';
}
