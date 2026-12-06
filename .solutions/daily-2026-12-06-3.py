def main():
    s, n = map(int, input().split())
    a = [s]
    while len(a) < n:
        last = a[-1]
        nxt = 0
        # 마지막 항 바로 앞부터 거꾸로 찾아 가장 최근에 나온 위치
        for j in range(len(a) - 2, -1, -1):
            if a[j] == last:
                nxt = (len(a) - 1) - j
                break
        a.append(nxt)
    print(a[n - 1])
    print(a.count(0), max(a))


main()
