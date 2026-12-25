import sys

def count(s):
    c = [0] * 26
    for ch in s:
        if 'a' <= ch <= 'z':
            c[ord(ch) - 97] += 1
    return c

lines = sys.stdin.read().split('\n')
have = count(lines[0])
q = int(lines[1])
ok = 0
out = []
for i in range(q):
    need = count(lines[2 + i])
    miss = []
    for k in range(26):
        if need[k] > have[k]:
            miss.append(chr(97 + k) + str(need[k] - have[k]))
    if miss:
        out.append("NO " + " ".join(miss))
    else:
        out.append("YES")
        ok += 1
out.append(str(ok))
print("\n".join(out))
