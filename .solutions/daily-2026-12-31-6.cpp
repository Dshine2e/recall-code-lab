#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<long long> sc(n + 1);
    for (int i = 1; i <= n; i++) cin >> sc[i];
    vector<vector<int>> adj(n + 1);
    for (int i = 0; i < m; i++) {
        int a, b;
        cin >> a >> b;
        adj[a].push_back(b);
        adj[b].push_back(a);
    }
    vector<char> vis(n + 1, 0);
    int groups = 0;
    long long bSum = -1, bSize = 1;
    int bMin = -1;
    vector<int> st;
    for (int s = 1; s <= n; s++) {
        if (vis[s]) continue;
        groups++;
        long long sum = 0, size = 0;
        vis[s] = 1;
        st.push_back(s);
        while (!st.empty()) {
            int v = st.back();
            st.pop_back();
            sum += sc[v];
            size++;
            for (int w : adj[v])
                if (!vis[w]) { vis[w] = 1; st.push_back(w); }
        }
        if (bMin < 0) { bSum = sum; bSize = size; bMin = s; continue; }
        long long l = sum * bSize, r = bSum * size;
        if (l > r || (l == r && size > bSize)) { bSum = sum; bSize = size; bMin = s; }
    }
    cout << groups << '\n' << bMin << ' ' << bSize << ' ' << bSum << '\n';
    return 0;
}
