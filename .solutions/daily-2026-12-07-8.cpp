#include <bits/stdc++.h>
using namespace std;

// 가장 앞선 순열: 작은 수부터 쓰되 '>' 가 이어지는 동안은 미뤄 두었다가 한꺼번에 거꾸로 내보냄(스택처럼)
vector<int> smallest(int n, const string& s) {
    vector<int> res, pend;
    for (int i = 1; i <= n; i++) {
        pend.push_back(i);
        if (i == n || s[i - 1] == '<') {
            while (!pend.empty()) { res.push_back(pend.back()); pend.pop_back(); }
        }
    }
    return res;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    string s;
    cin >> n >> s;
    vector<int> a = smallest(n, s);
    // 가장 뒤진 순열: 부등호를 모두 뒤집어 가장 앞선 순열을 구한 뒤 x -> n+1-x
    string t = s;
    for (char& c : t) c = (c == '<') ? '>' : '<';
    vector<int> b = smallest(n, t);
    for (int& x : b) x = n + 1 - x;
    string out;
    for (int i = 0; i < n; i++) { out += to_string(a[i]); out += (i + 1 < n ? ' ' : '\n'); }
    for (int i = 0; i < n; i++) { out += to_string(b[i]); out += (i + 1 < n ? ' ' : '\n'); }
    cout << out;
    return 0;
}
