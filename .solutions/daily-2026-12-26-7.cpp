#include <bits/stdc++.h>
using namespace std;

int n;
vector<string> g;
vector<int> pos, firstSol;
vector<bool> colUsed, diagA, diagB;
long long cnt = 0;

void go(int r) {
    if (r == n) {
        if (cnt == 0) firstSol = pos;
        cnt++;
        return;
    }
    for (int c = 0; c < n; c++) {
        if (g[r][c] == '#' || colUsed[c] || diagA[r + c] || diagB[r - c + n]) continue;
        colUsed[c] = diagA[r + c] = diagB[r - c + n] = true;
        pos.push_back(c + 1);
        go(r + 1);
        pos.pop_back();
        colUsed[c] = diagA[r + c] = diagB[r - c + n] = false;
    }
}

int main() {
    cin >> n;
    g.resize(n);
    for (auto& s : g) cin >> s;
    colUsed.assign(n, false);
    diagA.assign(2 * n, false);
    diagB.assign(2 * n, false);
    go(0);
    cout << cnt << "\n";
    if (cnt == 0) cout << -1 << "\n";
    else {
        for (int i = 0; i < n; i++) cout << (i ? " " : "") << firstSol[i];
        cout << "\n";
    }
}
