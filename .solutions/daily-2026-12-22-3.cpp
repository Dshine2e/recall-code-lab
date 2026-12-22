#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    map<string, int> cnt;
    map<string, string> first;
    vector<string> order;
    for (int i = 0; i < n; i++) {
        string name;
        cin >> name;
        string key = name;
        for (char &c : key) c = tolower((unsigned char)c);
        if (cnt.find(key) == cnt.end()) {
            cnt[key] = 0;
            first[key] = name;
            order.push_back(key);
        }
        int c = ++cnt[key];
        if (c == 1) cout << name << "\n";
        else cout << name << "(" << c << ")\n";
    }
    string best = order[0];
    for (auto &k : order)
        if (cnt[k] > cnt[best]) best = k;
    cout << first[best] << " " << cnt[best] << "\n";
    return 0;
}
