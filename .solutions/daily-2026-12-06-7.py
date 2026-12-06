import sys


def main():
    data = sys.stdin.read().split()
    pos = 0
    n = int(data[pos]); pos += 1
    courses = []
    for _ in range(n):
        k = int(data[pos]); pos += 1
        secs = []
        for _ in range(k):
            m = int(data[pos]); pos += 1
            secs.append([int(x) for x in data[pos:pos + m]])
            pos += m
        courses.append(secs)

    used = [False] * 41
    day_cnt = [0] * 6
    count = 0
    best = -1

    def go(idx, days):
        nonlocal count, best
        if idx == n:
            count += 1
            if best < 0 or days < best:
                best = days
            return
        for sec in courses[idx]:
            if any(used[t] for t in sec):
                continue
            nd = days
            for t in sec:
                used[t] = True
                d = (t - 1) // 8 + 1
                if day_cnt[d] == 0:
                    nd += 1
                day_cnt[d] += 1
            go(idx + 1, nd)
            for t in sec:
                used[t] = False
                day_cnt[(t - 1) // 8 + 1] -= 1

    go(0, 0)
    print(count)
    print(best)


main()
