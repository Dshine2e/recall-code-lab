import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = data[1:n]
    b = data[n:2 * n - 1]
    c = data[2 * n - 1:3 * n - 3]
    # 역 1 에서 출발해 첫 구간을 탄 뒤 역 2 에 있는 상태
    ta, ka = int(a[0]), 0
    tb, kb = int(b[0]), 0
    for i in range(1, n - 1):
        cost = int(c[i - 1])
        # 역 i+1 에서 갈아탈지 정한 뒤 다음 구간을 탄다
        na = min((ta, ka), (tb + cost, kb + 1))
        nb = min((tb, kb), (ta + cost, ka + 1))
        ta, ka = na[0] + int(a[i]), na[1]
        tb, kb = nb[0] + int(b[i]), nb[1]
    print(*min((ta, ka), (tb, kb)))

main()
