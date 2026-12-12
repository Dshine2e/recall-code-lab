#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<long long> s(n), e(n);
    for (int i = 0; i < n; i++) cin >> s[i] >> e[i];
    vector<int> order(n);
    iota(order.begin(), order.end(), 0);
    sort(order.begin(), order.end(), [&](int a, int b) {
        if (s[a] != s[b]) return s[a] < s[b];
        return a < b;
    });
    // priority_queue 는 최대 힙이므로 greater 로 최소 힙을 만든다
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<>> busy;
    priority_queue<int, vector<int>, greater<int>> freeRooms;
    int rooms = 0;
    vector<int> ans(n);
    for (int i : order) {
        while (!busy.empty() && busy.top().first <= s[i]) {
            freeRooms.push(busy.top().second);
            busy.pop();
        }
        int r;
        if (!freeRooms.empty()) { r = freeRooms.top(); freeRooms.pop(); }
        else r = ++rooms;
        ans[i] = r;
        busy.push({e[i], r});
    }
    string out = to_string(rooms) + "\n";
    for (int i = 0; i < n; i++) {
        if (i) out += ' ';
        out += to_string(ans[i]);
    }
    out += '\n';
    cout << out;
    return 0;
}
