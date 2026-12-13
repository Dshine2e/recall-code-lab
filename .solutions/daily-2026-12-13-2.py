import sys

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for k in range(1, t + 1):
        s = data[k]
        if s == s[::-1]:
            out.append("0")
            continue
        ans = -1
        for i in range(len(s)):
            r = s[:i] + s[i + 1:]
            if r == r[::-1]:
                ans = i + 1
                break
        out.append(str(ans))
    print("\n".join(out))

main()
