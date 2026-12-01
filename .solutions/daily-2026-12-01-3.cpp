#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    int m;
    cin >> s >> m;
    int have[26] = {0};
    for (char c : s) have[c - 'a']++;
    while (m--) {
        string w;
        cin >> w;
        int need[26] = {0};
        for (char c : w) need[c - 'a']++;
        int best = INT_MAX;
        for (int i = 0; i < 26; i++)
            if (need[i]) best = min(best, have[i] / need[i]);
        cout << best << '\n';
    }
    return 0;
}
