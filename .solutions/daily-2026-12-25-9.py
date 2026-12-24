import sys
from heapq import heappush, heappop


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    rem = [0] * (n + 1)        # 주문 번호마다 아직 남아 걸려 있는 수량
    side = [0] * (n + 1)
    buys = []                  # (-가격, 번호)
    sells = []                 # (가격, 번호)
    traded_q = 0
    traded_amt = 0
    last = -1
    cancels = 0
    rest_cnt = 0
    rest_q = 0
    pos = 1
    for k in range(1, n + 1):
        t = data[pos]
        if t == b"C":
            j = int(data[pos + 1]); pos += 2
            if rem[j] > 0:
                cancels += 1
                rest_cnt -= 1
                rest_q -= rem[j]
                rem[j] = 0
            continue
        p = int(data[pos + 1]); q = int(data[pos + 2]); pos += 3
        if t == b"B":
            while q and sells:
                sp, j = sells[0]
                if rem[j] == 0:
                    heappop(sells); continue
                if sp > p:
                    break
                x = min(q, rem[j])
                q -= x; rem[j] -= x
                traded_q += x; traded_amt += x * sp; last = sp
                rest_q -= x
                if rem[j] == 0:
                    rest_cnt -= 1
                    heappop(sells)
            if q:
                rem[k] = q; side[k] = 1
                heappush(buys, (-p, k))
                rest_cnt += 1; rest_q += q
        else:
            while q and buys:
                bp, j = buys[0]
                bp = -bp
                if rem[j] == 0:
                    heappop(buys); continue
                if bp < p:
                    break
                x = min(q, rem[j])
                q -= x; rem[j] -= x
                traded_q += x; traded_amt += x * bp; last = bp
                rest_q -= x
                if rem[j] == 0:
                    rest_cnt -= 1
                    heappop(buys)
            if q:
                rem[k] = q; side[k] = 2
                heappush(sells, (p, k))
                rest_cnt += 1; rest_q += q
    while buys and rem[buys[0][1]] == 0:
        heappop(buys)
    while sells and rem[sells[0][1]] == 0:
        heappop(sells)
    best_buy = -buys[0][0] if buys else -1
    best_sell = sells[0][0] if sells else -1
    print(traded_q, traded_amt, last)
    print(cancels)
    print(best_buy, best_sell)
    print(rest_cnt, rest_q)


main()
