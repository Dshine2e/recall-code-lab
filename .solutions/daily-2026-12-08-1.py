import sys

def equal_counts(cnt):
    vals = [c for c in cnt if c > 0]
    return len(set(vals)) == 1

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    out = []
    for k in range(1, t + 1):
        s = data[k]
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        if equal_counts(cnt):
            out.append("PERFECT")
            continue
        ok = False
        for i in range(26):
            if cnt[i] > 0:
                cnt[i] -= 1
                if equal_counts(cnt):
                    ok = True
                cnt[i] += 1
        out.append("ONE" if ok else "NO")
    print("\n".join(out))

main()
