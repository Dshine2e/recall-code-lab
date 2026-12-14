#include <bits/stdc++.h>
using namespace std;

long long M;
map<long long, pair<long long, string>> mem;  // 시작 -> (크기, 이름)
unordered_map<string, long long> where;      // 이름 -> 시작

int compactAll() {
    map<long long, pair<long long, string>> nm;
    long long cur = 0;
    int moved = 0;
    for (auto &kv : mem) {
        if (kv.first != cur) moved++;
        nm[cur] = kv.second;
        where[kv.second.second] = cur;
        cur += kv.second.first;
    }
    mem.swap(nm);
    return moved;
}

int main() {
    int q;
    cin >> M >> q;
    while (q--) {
        string cmd;
        cin >> cmd;
        if (cmd == "ALLOC") {
            string name;
            long long s;
            cin >> name >> s;
            if (where.count(name)) { cout << "ERROR\n"; continue; }
            long long last = 0, at = -1, usedSum = 0;
            for (auto &kv : mem) {
                if (at < 0 && kv.first - last >= s) at = last;
                last = kv.first + kv.second.first;
                usedSum += kv.second.first;
            }
            if (at < 0 && M - last >= s) at = last;
            if (at < 0 && M - usedSum >= s) {
                compactAll();
                at = usedSum;
            }
            if (at < 0) { cout << -1 << '\n'; continue; }
            mem[at] = {s, name};
            where[name] = at;
            cout << at << '\n';
        } else if (cmd == "FREE") {
            string name;
            cin >> name;
            auto it = where.find(name);
            if (it == where.end()) { cout << "ERROR\n"; continue; }
            long long st = it->second;
            cout << mem[st].first << '\n';
            mem.erase(st);
            where.erase(it);
        } else if (cmd == "COMPACT") {
            cout << compactAll() << '\n';
        } else {
            long long last = 0, big = 0;
            int gaps = 0;
            for (auto &kv : mem) {
                if (kv.first > last) { gaps++; big = max(big, kv.first - last); }
                last = kv.first + kv.second.first;
            }
            if (M > last) { gaps++; big = max(big, M - last); }
            cout << gaps << ' ' << big << '\n';
        }
    }
    return 0;
}
