# 서로 다른 값 20개(전체의 절반을 맞추는 조합이 아주 많은 경우)
n = 20
a = [50000 * i for i in range(1, n + 1)]
print(n, sum(a) // 2)
print(" ".join(map(str, a)))
