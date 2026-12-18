import sys


def contrib(a, bigger):
    """모든 구간에서 '대표값'(bigger=True 면 최댓값, False 면 최솟값)의 합.
    같은 값이 여럿이면 가장 왼쪽 것을 대표로 본다:
    왼쪽으로는 같은 값에서 멈추고(엄격하지 않게), 오른쪽으로는 같은 값을 넘어간다(엄격하게)."""
    n = len(a)
    if bigger:
        def beats(x, y):  # x 가 y 를 막는가
            return x >= y
        def beats_r(x, y):
            return x > y
    else:
        def beats(x, y):
            return x <= y
        def beats_r(x, y):
            return x < y
    left = [0] * n
    st = []
    for i in range(n):
        while st and not beats(a[st[-1]], a[i]):
            st.pop()
        left[i] = i - (st[-1] if st else -1)
        st.append(i)
    right = [0] * n
    st = []
    for i in range(n - 1, -1, -1):
        while st and not beats_r(a[st[-1]], a[i]):
            st.pop()
        right[i] = (st[-1] if st else n) - i
        st.append(i)
    return sum(a[i] * left[i] * right[i] for i in range(n))


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = [int(x) for x in data[1:1 + n]]
    smax = contrib(a, True)
    smin = contrib(a, False)
    print(smax)
    print(smin)
    print(smax - smin)


main()
