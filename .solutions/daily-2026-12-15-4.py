import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, end = int(data[0]), int(data[1])
    start = {}   # 지금 빌려 간 사람 -> 빌린 시각
    total = {}   # 사람 -> 지금까지 탄 시간 합
    p = 2
    for _ in range(n):
        t = int(data[p]); who = data[p + 1].decode(); kind = data[p + 2]
        p += 3
        if kind == b'OUT':
            start[who] = t
            if who not in total:
                total[who] = 0
        else:
            total[who] += t - start.pop(who)
    for who, t in start.items():
        total[who] += end - t
    best = min(total.items(), key=lambda kv: (-kv[1], kv[0]))
    print(len(total), len(start))
    print(best[0], best[1])

main()
