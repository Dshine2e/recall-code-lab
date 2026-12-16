#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<ll, int> State;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<ll> a(n - 1), b(n - 1), c(max(0, n - 2));
    for (auto& v : a) cin >> v;
    for (auto& v : b) cin >> v;
    for (auto& v : c) cin >> v;
    State onA = {a[0], 0}, onB = {b[0], 0};
    for (int i = 1; i < n - 1; i++) {
        State stayA = min(onA, State{onB.first + c[i - 1], onB.second + 1});
        State stayB = min(onB, State{onA.first + c[i - 1], onA.second + 1});
        onA = {stayA.first + a[i], stayA.second};
        onB = {stayB.first + b[i], stayB.second};
    }
    State ans = min(onA, onB);
    cout << ans.first << ' ' << ans.second << '\n';
    return 0;
}
