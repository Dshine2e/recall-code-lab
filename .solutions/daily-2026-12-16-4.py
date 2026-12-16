import sys

def main():
    lines = sys.stdin.read().split("\n")
    n = int(lines[0])
    cnt = {"INFO": 0, "WARN": 0, "ERROR": 0}
    err = {}
    for i in range(1, n + 1):
        line = lines[i].rstrip("\r")
        t = line[1:9]
        rest = line[11:]
        level, rest = rest.split(" ", 1)
        module = rest[:rest.index(":")]
        cnt[level] += 1
        if level == "ERROR":
            if module in err:
                e = err[module]
                e[0] += 1
                e[2] = t
            else:
                err[module] = [1, t, t]
    out = [f"INFO {cnt['INFO']} WARN {cnt['WARN']} ERROR {cnt['ERROR']}"]
    if not err:
        out.append("NO ERROR")
    for m in sorted(err, key=lambda m: (-err[m][0], m)):
        c, a, b = err[m]
        out.append(f"{m} {c} {a} {b}")
    print("\n".join(out))

main()
