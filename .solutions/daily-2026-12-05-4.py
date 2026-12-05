import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1 + n]))
    left = [0] * n   # 왼쪽으로 더 작은 값을 만나기 전까지 고를 수 있는 시작 날 수
    st = []
    for i in range(n):
        while st and a[st[-1]] >= a[i]:
            st.pop()
        left[i] = i - (st[-1] if st else -1)
        st.append(i)
    total = 0
    st = []
    for i in range(n - 1, -1, -1):
        while st and a[st[-1]] > a[i]:
            st.pop()
        right = (st[-1] if st else n) - i
        total += a[i] * left[i] * right
        st.append(i)
    print(total)


main()
