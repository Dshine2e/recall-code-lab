import sys

def left_counts(h):
    res = [0] * len(h)
    st_h = []
    st_c = []
    for j, x in enumerate(h):
        cnt = 0
        while st_h and st_h[-1] < x:
            cnt += st_c.pop()
            st_h.pop()
        same = 0
        if st_h and st_h[-1] == x:
            same = st_c.pop()
            st_h.pop()
            cnt += same
        if st_h:
            cnt += 1
        st_h.append(x)
        st_c.append(same + 1)
        res[j] = cnt
    return res

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    h = [int(x) for x in data[1:1 + n]]
    left = left_counts(h)
    right = left_counts(h[::-1])[::-1]
    total = sum(left)
    sys.stdout.write(str(total) + "\n" + " ".join(str(a + b) for a, b in zip(left, right)) + "\n")

main()
