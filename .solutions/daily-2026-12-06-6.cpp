#include <bits/stdc++.h>
using namespace std;

// 독립 구현: 같은 종류의 이웃 칸을 유니온 파인드로 묶은 뒤 묶음별로 정보 모으기
vector<int> par;
int findRoot(int x) {
    while (par[x] != x) x = par[x] = par[par[x]];
    return x;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int R, C;
    cin >> R >> C;
    vector<string> g(R);
    for (auto& row : g) cin >> row;
    int n = R * C;
    par.resize(n);
    iota(par.begin(), par.end(), 0);
    for (int i = 0; i < R; i++)
        for (int j = 0; j < C; j++) {
            if (i + 1 < R && g[i][j] == g[i + 1][j]) par[findRoot(i * C + j)] = findRoot((i + 1) * C + j);
            if (j + 1 < C && g[i][j] == g[i][j + 1]) par[findRoot(i * C + j)] = findRoot(i * C + j + 1);
        }
    vector<int> sz(n, 0);
    vector<char> border(n, 0);
    for (int i = 0; i < R; i++)
        for (int j = 0; j < C; j++) {
            int root = findRoot(i * C + j);
            sz[root]++;
            if (i == 0 || j == 0 || i == R - 1 || j == C - 1) border[root] = 1;
        }
    int islands = 0, lakes = 0, biggest = 0;
    for (int v = 0; v < n; v++) {
        if (findRoot(v) != v) continue;
        if (g[v / C][v % C] == '#') islands++;
        else if (!border[v]) {
            lakes++;
            biggest = max(biggest, sz[v]);
        }
    }
    cout << islands << " " << lakes << " " << biggest << "\n";
    return 0;
}
