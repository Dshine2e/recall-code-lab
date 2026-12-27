import sys

def main():
    lines = sys.stdin.read().split("\n")
    n = int(lines[0])
    out = []
    mins = []
    for i in range(1, n + 1):
        ampm, hm = lines[i].split()
        hh, mm = map(int, hm.split(":"))
        if ampm == "AM":
            hour = 0 if hh == 12 else hh
        else:
            hour = 12 if hh == 12 else hh + 12
        t = hour * 60 + mm
        mins.append(t)
        out.append(f"{t // 60:02d}:{t % 60:02d}")
    out.append(str(max(mins) - min(mins)))
    print("\n".join(out))

main()
