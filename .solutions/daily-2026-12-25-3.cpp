#include <bits/stdc++.h>
using namespace std;

int main() {
    int A, L, M;
    cin >> A >> L >> M;
    vector<long long> age(L, 0);
    age[0] = 1;
    long long best = -1;
    int bestMonth = 0;
    for (int month = 1; month <= M; month++) {
        long long born = 0;
        for (int k = A; k < L; k++) born += age[k];
        for (int k = L - 1; k >= 1; k--) age[k] = age[k - 1];
        age[0] = born;
        long long total = 0;
        for (int k = 0; k < L; k++) total += age[k];
        cout << total << (month == M ? '\n' : ' ');
        if (total > best) {
            best = total;
            bestMonth = month;
        }
    }
    cout << best << " " << bestMonth << "\n";
    return 0;
}
