#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, k;
    cin >> n >> k;
    map<string, int> idx;
    vector<string> words;
    vector<int> wrong, total;
    for (int i = 0; i < n; i++) {
        string w, r;
        cin >> w >> r;
        auto it = idx.find(w);
        int id;
        if (it == idx.end()) {
            id = words.size();
            idx[w] = id;
            words.push_back(w);
            wrong.push_back(0);
            total.push_back(0);
        } else {
            id = it->second;
        }
        total[id]++;
        if (r == "X") wrong[id]++;
    }
    int never = 0;
    for (int i = 0; i < (int)words.size(); i++) if (wrong[i] == 0) never++;
    cout << words.size() << ' ' << never << '\n';
    vector<int> pick;
    for (int i = 0; i < (int)words.size(); i++) if (wrong[i] >= k) pick.push_back(i);
    stable_sort(pick.begin(), pick.end(), [&](int a, int b) { return wrong[a] > wrong[b]; });
    if (pick.empty()) cout << "NONE\n";
    for (int i : pick) cout << words[i] << ' ' << wrong[i] << ' ' << total[i] << '\n';
    return 0;
}
