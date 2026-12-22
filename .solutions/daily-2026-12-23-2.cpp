#include <bits/stdc++.h>
using namespace std;
int main() {
    vector<string> words;
    string w;
    while (cin >> w) words.push_back(w);
    int cnt = 0;
    string best;
    for (size_t i = 0; i < words.size(); i++) {
        string r = words[i];
        reverse(r.begin(), r.end());
        cout << r << (i + 1 < words.size() ? " " : "\n");
        string low = words[i];
        for (char &c : low) c = tolower(c);
        string lr = low;
        reverse(lr.begin(), lr.end());
        if (low == lr) {
            cnt++;
            if (words[i].size() > best.size()) best = words[i];
        }
    }
    cout << cnt << "\n" << (cnt ? best : string("NONE")) << "\n";
}
