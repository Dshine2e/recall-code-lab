import sys


def main():
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    s = data[2]
    st = []
    left = k
    for ch in s:
        while left > 0 and st and st[-1] > ch:
            st.pop()
            left -= 1
        st.append(ch)
    keep = n - k
    print("".join(st[:keep]))


main()
