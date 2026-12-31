#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long w;
    int c;
    cin >> n >> w >> c;
    queue<long long> q;
    vector<int> rej;
    int acc = 0;
    for (int i = 1; i <= n; i++) {
        long long t;
        cin >> t;
        while (!q.empty() && q.front() + w <= t) q.pop();
        if ((int)q.size() < c) { q.push(t); acc++; }
        else rej.push_back(i);
    }
    cout << acc << "\n";
    if (rej.empty()) cout << "NONE\n";
    else {
        string s;
        for (size_t i = 0; i < rej.size(); i++) { if (i) s += ' '; s += to_string(rej[i]); }
        cout << s << "\n";
    }
    return 0;
}
