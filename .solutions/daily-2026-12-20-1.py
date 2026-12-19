import sys

line = sys.stdin.readline().rstrip("\n").rstrip("\r")
cnt = [0] * 26
for ch in line:
    c = ch.lower()
    if "a" <= c <= "z":
        cnt[ord(c) - 97] += 1
used = [(-cnt[i], i) for i in range(26) if cnt[i] > 0]
used.sort()
once = sum(1 for c in cnt if c == 1)
out = [f"{len(used)} {once}"]
for neg, i in used:
    out.append(f"{chr(97 + i)} {-neg}")
print("\n".join(out))
