import sys


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    words = data[1:1 + n]
    common = [10**9] * 26
    out = []
    for w in words:
        cnt = [0] * 26
        for ch in w:
            cnt[ord(ch) - ord('a')] += 1
        best = 0
        for i in range(26):
            if cnt[i] > cnt[best]:
                best = i
        out.append(f"{chr(ord('a') + best)} {cnt[best]}")
        for i in range(26):
            common[i] = min(common[i], cnt[i])
    res = "".join(chr(ord('a') + i) * common[i] for i in range(26))
    out.append(res if res else "-")
    print("\n".join(out))


main()
