#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int L, P, T;
    long long K;
    cin >> L >> P >> K >> T;
    vector<int> jump(L);
    for (auto &v : jump) cin >> v;
    vector<int> dice(T);
    for (auto &v : dice) cin >> v;
    vector<int> pos(P + 1, 0), occ(L, 0);
    vector<long long> laps(P + 1, 0);
    long long captures = 0;
    int win = -1, winT = -1;
    for (int t = 0; t < T; t++) {
        int me = t % P + 1;
        int cur = pos[me];
        if (cur != 0) occ[cur] = 0;
        cur += dice[t];
        if (cur >= L) { cur -= L; laps[me]++; }
        if (jump[cur] > 0) {
            cur += jump[cur];
            if (cur >= L) { cur -= L; laps[me]++; }
        }
        pos[me] = cur;
        if (laps[me] >= K) { win = me; winT = t + 1; break; }
        if (cur != 0) {
            if (occ[cur]) { pos[occ[cur]] = 0; captures++; }
            occ[cur] = me;
        }
    }
    string out;
    if (win < 0) out += "NONE\n";
    else out += "WIN " + to_string(win) + " " + to_string(winT) + "\n";
    out += to_string(captures) + "\n";
    for (int p = 1; p <= P; p++) out += to_string(pos[p]) + " " + to_string(laps[p]) + "\n";
    cout << out;
    return 0;
}
