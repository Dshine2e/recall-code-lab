#include <bits/stdc++.h>
using namespace std;

int main() {
    int n, k;
    string s;
    cin >> n >> k >> s;
    // X 위치를 모아 두고, 연속한 K+1 개의 X 사이(양끝 포함) 구간을 후보로 본다
    vector<int> xs;
    xs.push_back(-1);
    for (int i = 0; i < n; i++) if (s[i] == 'X') xs.push_back(i);
    xs.push_back(n);
    int m = (int)xs.size() - 2;  // X 개수
    // 왼쪽 끝 l 마다 가장 긴 창을 구한다: l 이후 X 를 K 개까지 품고 K+1 번째 X 직전까지
    int best = 0, start = 0, cnt = 0;
    int p = 1; // xs[p] = l 이상인 첫 X
    for (int l = 0; l < n; l++) {
        while (xs[p] < l) p++;
        int q = p + k;                       // l 이후 (K+1) 번째 X 의 xs 인덱스
        int r = (q <= m) ? xs[q] : n;        // 창은 r 직전까지
        int len = r - l;
        if (len > best) { best = len; start = l + 1; cnt = 1; }
        else if (len == best && len > 0) cnt++;  // 시작이 다르면 다른 기간
    }
    cout << best << ' ' << start << ' ' << cnt << '\n';
    return 0;
}
