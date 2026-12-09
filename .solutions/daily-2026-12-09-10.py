import sys

MOD = 1_000_000_007

def main():
    data = sys.stdin.read().split()
    a, b = data[0], data[1]
    n, m = len(a), len(b)
    # L[i][j]: a[i:] 와 b[j:] 의 가장 짧은 공통 초수열 길이, C[i][j]: 그런 문자열 수
    L = [[0] * (m + 1) for _ in range(n + 1)]
    C = [[1] * (m + 1) for _ in range(n + 1)]
    for j in range(m + 1):
        L[n][j] = m - j
    for i in range(n - 1, -1, -1):
        Li, Ld = L[i], L[i + 1]
        Ci, Cd = C[i], C[i + 1]
        ai = a[i]
        Li[m] = n - i
        for j in range(m - 1, -1, -1):
            if ai == b[j]:
                Li[j] = Ld[j + 1] + 1
                Ci[j] = Cd[j + 1]
            else:
                x, y = Ld[j], Li[j + 1]
                if x < y:
                    Li[j] = x + 1
                    Ci[j] = Cd[j]
                elif y < x:
                    Li[j] = y + 1
                    Ci[j] = Ci[j + 1]
                else:
                    Li[j] = x + 1
                    Ci[j] = (Cd[j] + Ci[j + 1]) % MOD
    out = []
    i = j = 0
    while i < n and j < m:
        if a[i] == b[j]:
            out.append(a[i])
            i += 1
            j += 1
        else:
            need = L[i][j] - 1
            take_a = L[i + 1][j] == need
            take_b = L[i][j + 1] == need
            if take_a and (not take_b or a[i] < b[j]):
                out.append(a[i])
                i += 1
            else:
                out.append(b[j])
                j += 1
    out.append(a[i:])
    out.append(b[j:])
    print(L[0][0])
    print(C[0][0] % MOD)
    print("".join(out))

main()
