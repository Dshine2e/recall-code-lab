# 답이 1이 되도록 100만 이하 소수를 모두 넣고 나머지를 1로 채운다: 큰 수부터 끝까지 훑어야 하고 쌍 수가 int 범위를 넘는다
N = 200000
M = 1000000
sieve = bytearray([1]) * (M + 1)
sieve[0] = sieve[1] = 0
for i in range(2, int(M ** 0.5) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(range(i * i, M + 1, i)))
primes = [i for i in range(M + 1) if sieve[i]]
a = primes + [1] * (N - len(primes))
a = a[::-1]
print(N)
print(" ".join(map(str, a)))
