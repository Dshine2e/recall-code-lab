#include <bits/stdc++.h>
using namespace std;
int main() {
    string s;
    getline(cin, s);
    if (!s.empty() && s.back() == '\r') s.pop_back();
    vector<string> fields;
    string cur;
    // 상태: 0 = 필드 시작, 1 = 따옴표 없는 필드 안, 2 = 따옴표 안, 3 = 따옴표 안에서 '"' 를 막 만남
    int st = 0;
    for (char c : s) {
        if (st == 0) {
            if (c == '"') st = 2;
            else if (c == ',') { fields.push_back(cur); cur.clear(); }
            else { cur += c; st = 1; }
        } else if (st == 1) {
            if (c == ',') { fields.push_back(cur); cur.clear(); st = 0; }
            else cur += c;
        } else if (st == 2) {
            if (c == '"') st = 3;
            else cur += c;
        } else {  // st == 3
            if (c == '"') { cur += '"'; st = 2; }
            else { // c == ','  닫는 따옴표 뒤
                fields.push_back(cur); cur.clear(); st = 0;
            }
        }
    }
    fields.push_back(cur);
    string out = to_string(fields.size()) + "\n";
    for (auto &f : fields) { out += f.empty() ? "(empty)" : f; out += '\n'; }
    fwrite(out.data(), 1, out.size(), stdout);
}
