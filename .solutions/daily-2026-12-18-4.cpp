#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t, s;
    cin >> t >> s;
    vector<int> solved(t + 1, 0), penalty(t + 1, 0), last(t + 1, 0);
    vector<array<int, 26>> wrong(t + 1);
    vector<array<bool, 26>> done(t + 1);
    for (int i = 0; i <= t; i++) { wrong[i].fill(0); done[i].fill(false); }
    for (int k = 0; k < s; k++) {
        int tm, team;
        string prob, res;
        cin >> tm >> team >> prob >> res;
        int p = prob[0] - 'A';
        if (done[team][p]) continue;
        if (res == "AC") {
            done[team][p] = true;
            solved[team]++;
            penalty[team] += tm + 20 * wrong[team][p];
            last[team] = tm;
        } else {
            wrong[team][p]++;
        }
    }
    vector<int> order(t);
    iota(order.begin(), order.end(), 1);
    sort(order.begin(), order.end(), [&](int a, int b) {
        if (solved[a] != solved[b]) return solved[a] > solved[b];
        if (penalty[a] != penalty[b]) return penalty[a] < penalty[b];
        if (last[a] != last[b]) return last[a] < last[b];
        return a < b;
    });
    string out;
    int rank = 0;
    for (int pos = 0; pos < t; pos++) {
        int i = order[pos];
        if (pos == 0) rank = 1;
        else {
            int j = order[pos - 1];
            if (solved[i] != solved[j] || penalty[i] != penalty[j] || last[i] != last[j]) rank = pos + 1;
        }
        out += to_string(rank) + " " + to_string(i) + " " + to_string(solved[i]) + " " + to_string(penalty[i]) + "\n";
    }
    cout << out;
    return 0;
}
