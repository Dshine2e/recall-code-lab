#include <bits/stdc++.h>
using namespace std;

// 한 일을 (+글자) 또는 (-글자) 로 기록한다. 되돌리기는 반대로 적용.
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int q;
    cin >> q;
    string text;
    vector<pair<int, char>> undoSt, redoSt;  // first: 1 = 입력, -1 = 지우기
    long long wasted = 0;
    auto apply = [&](pair<int, char> op, bool forward) {
        int dir = forward ? op.first : -op.first;
        if (dir == 1) text.push_back(op.second);
        else text.pop_back();
    };
    while (q--) {
        string cmd;
        cin >> cmd;
        if (cmd == "TYPE") {
            char c;
            cin >> c;
            pair<int, char> op = {1, c};
            apply(op, true);
            undoSt.push_back(op);
            redoSt.clear();
        } else if (cmd == "DEL") {
            if (text.empty()) { wasted++; continue; }
            pair<int, char> op = {-1, text.back()};
            apply(op, true);
            undoSt.push_back(op);
            redoSt.clear();
        } else if (cmd == "UNDO") {
            if (undoSt.empty()) { wasted++; continue; }
            auto op = undoSt.back();
            undoSt.pop_back();
            apply(op, false);
            redoSt.push_back(op);
        } else {
            if (redoSt.empty()) { wasted++; continue; }
            auto op = redoSt.back();
            redoSt.pop_back();
            apply(op, true);
            undoSt.push_back(op);
        }
    }
    cout << (text.empty() ? string("EMPTY") : text) << "\n" << wasted << "\n";
    return 0;
}
