import sys

def main():
    data = sys.stdin.read().split()
    have = [0] * 26
    for ch in data[0]:
        have[ord(ch) - 97] += 1
    m = int(data[1])
    out = []
    for w in data[2:2 + m]:
        need = [0] * 26
        for ch in w:
            need[ord(ch) - 97] += 1
        best = None
        for i in range(26):
            if need[i]:
                k = have[i] // need[i]
                best = k if best is None else min(best, k)
        out.append(str(best))
    print("\n".join(out))

main()
