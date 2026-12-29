import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    st = []  # [번호, 방향, 남은 힘], 왼쪽에서부터 살아 있는 로봇
    for i in range(n):
        d = data[1 + 2 * i].decode()
        p = int(data[2 + 2 * i])
        if d == "R":
            st.append([i + 1, "R", p])
            continue
        alive = True
        while st and st[-1][1] == "R":
            top = st[-1]
            if top[2] > p:
                top[2] -= p
                alive = False
                break
            if top[2] == p:
                st.pop()
                alive = False
                break
            p -= top[2]
            st.pop()
        if alive:
            st.append([i + 1, "L", p])
    out = [str(len(st))]
    if st:
        out.append(" ".join(f"{a}:{c}" for a, _, c in st))
    else:
        out.append("-1")
    print("\n".join(out))


main()
