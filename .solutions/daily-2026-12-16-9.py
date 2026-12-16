import sys

MOD = 1_000_000_007

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1 + n]))
    vals = sorted(set(a))
    rank = {v: i + 1 for i, v in enumerate(vals)}
    m = len(vals)
    tl = [0] * (m + 1)  # 펜윅: 그 구간에서 끝나는 가장 긴 길이
    tc = [0] * (m + 1)  # 그 길이를 내는 수열 수
    best_len, best_cnt = 0, 0
    for v in a:
        r = rank[v]
        # 값이 r 보다 작은(1..r-1) 쪽에서 가장 긴 길이와 개수
        i = r - 1
        L, C = 0, 1
        while i > 0:
            if tl[i] > L:
                L, C = tl[i], tc[i]
            elif tl[i] == L and L > 0:
                C += tc[i]
            i -= i & -i
        L += 1
        C %= MOD
        if L > best_len:
            best_len, best_cnt = L, C
        elif L == best_len:
            best_cnt = (best_cnt + C) % MOD
        i = r
        while i <= m:
            if L > tl[i]:
                tl[i], tc[i] = L, C
            elif L == tl[i]:
                tc[i] = (tc[i] + C) % MOD
            i += i & -i
    print(best_len, best_cnt)

main()
