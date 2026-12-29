#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> id;
    vector<char> dir;
    vector<long long> pw;
    for (int i = 1; i <= n; i++) {
        char d;
        long long p;
        cin >> d >> p;
        if (d == 'R') {
            id.push_back(i); dir.push_back('R'); pw.push_back(p);
            continue;
        }
        bool alive = true;
        while (!id.empty() && dir.back() == 'R') {
            if (pw.back() > p) { pw.back() -= p; alive = false; break; }
            if (pw.back() == p) { id.pop_back(); dir.pop_back(); pw.pop_back(); alive = false; break; }
            p -= pw.back();
            id.pop_back(); dir.pop_back(); pw.pop_back();
        }
        if (alive) { id.push_back(i); dir.push_back('L'); pw.push_back(p); }
    }
    cout << id.size() << "\n";
    if (id.empty()) cout << -1 << "\n";
    else {
        string s;
        for (size_t k = 0; k < id.size(); k++) {
            if (k) s += ' ';
            s += to_string(id[k]) + ":" + to_string(pw[k]);
        }
        cout << s << "\n";
    }
    return 0;
}
