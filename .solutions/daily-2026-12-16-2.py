import sys

def hm(s):
    h, m = s.split(":")
    return int(h) * 60 + int(m)

def offset(s):
    sign = -1 if s[0] == "-" else 1
    return sign * hm(s[1:])

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    out = []
    for i in range(n):
        dep, oa, dur, ob = data[1 + 4 * i: 5 + 4 * i]
        local = hm(dep) - offset(oa) + hm(dur) + offset(ob)
        day, t = divmod(local, 1440)
        out.append(f"{t // 60:02d}:{t % 60:02d} {'+' if day >= 0 else '-'}{abs(day)}")
    print("\n".join(out))

main()
