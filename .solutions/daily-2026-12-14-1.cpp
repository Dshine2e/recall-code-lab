#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> common(26, INT_MAX);
    for (int k = 0; k < n; k++) {
        string w;
        cin >> w;
        int cnt[26] = {0};
        for (char c : w) cnt[c - 'a']++;
        int best = 0;
        for (int i = 1; i < 26; i++)
            if (cnt[i] > cnt[best]) best = i;
        cout << char('a' + best) << ' ' << cnt[best] << '\n';
        for (int i = 0; i < 26; i++) common[i] = min(common[i], cnt[i]);
    }
    string res;
    for (int i = 0; i < 26; i++) res += string(common[i], char('a' + i));
    cout << (res.empty() ? "-" : res) << '\n';
    return 0;
}
