#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<int> deck(n);
    for (int i = 0; i < n; i++) deck[i] = i + 1;
    for (int q = 0; q < m; q++) {
        string cmd;
        cin >> cmd;
        if (cmd == "CUT") {
            int k; cin >> k;
            rotate(deck.begin(), deck.begin() + k, deck.end());
        } else if (cmd == "TURN") {
            int k; cin >> k;
            reverse(deck.begin(), deck.begin() + k);
        } else {
            int half = (n + 1) / 2;
            vector<int> nd;
            for (int i = 0; i < half; i++) {
                nd.push_back(deck[i]);
                if (half + i < n) nd.push_back(deck[half + i]);
            }
            deck = nd;
        }
    }
    for (int i = 0; i < n; i++) cout << deck[i] << (i + 1 < n ? ' ' : '\n');
    int same = 0;
    for (int i = 0; i < n; i++) if (deck[i] == i + 1) same++;
    cout << same << '\n';
    return 0;
}
