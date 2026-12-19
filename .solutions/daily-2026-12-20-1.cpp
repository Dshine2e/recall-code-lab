#include <bits/stdc++.h>
using namespace std;

int main() {
    string s;
    getline(cin, s);
    int cnt[26] = {0};
    for (char ch : s) {
        if (ch >= 'A' && ch <= 'Z') cnt[ch - 'A']++;
        else if (ch >= 'a' && ch <= 'z') cnt[ch - 'a']++;
    }
    vector<int> idx;
    int once = 0;
    for (int i = 0; i < 26; i++) {
        if (cnt[i] > 0) idx.push_back(i);
        if (cnt[i] == 1) once++;
    }
    stable_sort(idx.begin(), idx.end(), [&](int a, int b) { return cnt[a] > cnt[b]; });
    printf("%d %d\n", (int)idx.size(), once);
    for (int i : idx) printf("%c %d\n", 'a' + i, cnt[i]);
    return 0;
}
