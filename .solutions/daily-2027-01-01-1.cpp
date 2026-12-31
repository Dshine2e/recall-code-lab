#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    getline(cin, s);
    int cnt[26] = {0}, first[26];
    for (int i = 0; i < 26; i++) first[i] = INT_MAX;
    for (int i = 0; i < (int)s.size(); i++) {
        char c = s[i];
        if (c < 'a' || c > 'z') continue;
        cnt[c - 'a']++;
        if (first[c - 'a'] == INT_MAX) first[c - 'a'] = i;
    }
    vector<int> letters;
    for (int i = 0; i < 26; i++) if (cnt[i] > 0) letters.push_back(i);
    sort(letters.begin(), letters.end(), [&](int a, int b) { return first[a] < first[b]; });
    string once;
    for (int c : letters) if (cnt[c] == 1) once += char('a' + c);
    cout << (once.empty() ? "NONE" : once) << "\n";
    int best = letters[0];
    for (int c : letters) if (cnt[c] > cnt[best]) best = c;
    cout << char('a' + best) << " " << cnt[best] << "\n";
    return 0;
}
