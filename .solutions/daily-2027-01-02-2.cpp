#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<vector<int>> g(n, vector<int>(m));
    vector<int> rowSum(n, 0), colSum(m, 0);
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++) {
            cin >> g[i][j];
            rowSum[i] += g[i][j];
            colSum[j] += g[i][j];
        }
    int total = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) cout << g[i][j] << " ";
        cout << rowSum[i] << "\n";
        total += rowSum[i];
    }
    for (int j = 0; j < m; j++) cout << colSum[j] << " ";
    cout << total << "\n";
    int bc = 0, br = 0;
    for (int j = 1; j < m; j++) if (colSum[j] > colSum[bc]) bc = j;
    for (int i = 1; i < n; i++) if (rowSum[i] > rowSum[br]) br = i;
    cout << bc + 1 << " " << br + 1 << "\n";
    return 0;
}
