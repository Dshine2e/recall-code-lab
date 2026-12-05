import sys


def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    st = []
    deepest = 0
    ignored = 0
    for k in range(q):
        path = data[2 + 2 * k].decode()
        if path.startswith("/"):
            st.clear()
        for part in path.split("/"):
            if part == "" or part == ".":
                continue
            if part == "..":
                if st:
                    st.pop()
                else:
                    ignored += 1
            else:
                st.append(part)
        deepest = max(deepest, len(st))
    print("/" + "/".join(st))
    print(deepest, ignored)


main()
