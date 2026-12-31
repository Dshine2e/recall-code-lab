import sys


def main():
    data = sys.stdin.read().split()
    h_alone, h_guard, h_max = int(data[0]), int(data[1]), int(data[2])
    n = int(data[3])
    out = []
    ok = 0
    pos = 4
    for _ in range(n):
        name = data[pos]
        height = int(data[pos + 1])
        age = int(data[pos + 2])
        guardian = data[pos + 3] == "Y"
        sick = data[pos + 4] == "Y"
        pos += 5
        if sick:
            res = "REJECT-HEALTH"
        elif height > h_max:
            res = "REJECT-TALL"
        elif height < h_guard:
            res = "REJECT-SHORT"
        elif height < h_alone or age < 7:
            res = "OK-WITH-GUARDIAN" if guardian else "REJECT-NEED-GUARDIAN"
        else:
            res = "OK"
        if res.startswith("OK"):
            ok += 1
        out.append(f"{name} {res}")
    out.append(str(ok))
    print("\n".join(out))


main()
