import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    NEG = (-1, 0)  # 불가능한 상태 표시(수입은 0 이상이라 -1 이면 불가능)
    # 상태: (수입, -근무일 수) 를 크게
    r0, w1, w2 = (0, 0), NEG, NEG
    for i in range(n):
        a = int(data[1 + i])
        n0 = max(r0, w1, w2)
        if a < 0:
            n1 = n2 = NEG
        else:
            n1 = (r0[0] + a, r0[1] - 1)
            n2 = (w1[0] + a, w1[1] - 1) if w1[0] >= 0 else NEG
        r0, w1, w2 = n0, n1, n2
    best = max(r0, w1, w2)
    print(best[0], -best[1])

main()
