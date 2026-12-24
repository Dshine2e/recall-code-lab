#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<string> st;
    size_t deepest = 0;
    for (int i = 1; i <= n; i++) {
        string t;
        cin >> t;
        int kind;          // 0 여는 태그, 1 닫는 태그, 2 스스로 닫는 태그
        string name;
        if (t[1] == '/') { kind = 1; name = t.substr(2, t.size() - 3); }
        else if (t[t.size() - 2] == '/') { kind = 2; name = t.substr(1, t.size() - 3); }
        else { kind = 0; name = t.substr(1, t.size() - 2); }
        if (kind == 1) {
            if (st.empty() || st.back() != name) { cout << "ERROR " << i << "\n"; return 0; }
            st.pop_back();
        } else {
            if (!st.empty() && st.back() == name) { cout << "ERROR " << i << "\n"; return 0; }
            deepest = max(deepest, st.size() + 1);
            if (kind == 0) st.push_back(name);
        }
    }
    if (!st.empty()) cout << "UNCLOSED " << st.size() << "\n";
    else cout << "OK " << deepest << "\n";
    return 0;
}
