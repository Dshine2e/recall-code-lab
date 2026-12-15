import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    c = [list(map(int, data[2 + i * n: 2 + (i + 1) * n])) for i in range(n)]
    full = 1 << n
    # pair_with[i][m] = 사람 i 와 집합 m 의 각 사람 사이 궁합 합
    score = [0] * full
    pc = [0] * full
    for m in range(1, full):
        low = (m & -m).bit_length() - 1
        rest = m & (m - 1)
        s = score[rest]
        row = c[low]
        r = rest
        while r:
            j = (r & -r).bit_length() - 1
            s += row[j]
            r &= r - 1
        score[m] = s
        pc[m] = pc[rest] + 1
    # 값 하나에 (점수, -방 수) 를 함께 담는다: 점수 * 100 - 방 수
    NEG = -(10 ** 18)
    val = [score[m] * 100 - 1 if pc[m] <= k else NEG for m in range(full)]
    dp = [NEG] * full
    dp[0] = 0
    for mask in range(1, full):
        low = mask & -mask
        rest = mask ^ low
        best = NEG
        sub = rest
        while True:
            g = sub | low
            v = val[g]
            if v != NEG:
                cand = dp[mask ^ g] + v
                if cand > best:
                    best = cand
            if sub == 0:
                break
            sub = (sub - 1) & rest
        dp[mask] = best
    ans = dp[full - 1]
    rooms = (-ans) % 100
    total = (ans + rooms) // 100
    print(total, rooms)

main()
