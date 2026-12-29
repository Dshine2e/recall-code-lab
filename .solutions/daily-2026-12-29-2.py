import sys

data = sys.stdin.read().split()
t = int(data[0])
out = []
for i in range(1, t + 1):
    x = int(data[i])
    steps = 0
    while str(x) != str(x)[::-1] and steps < 10:
        x += int(str(x)[::-1])
        steps += 1
    if str(x) == str(x)[::-1]:
        out.append(f"{steps} {x}")
    else:
        out.append(f"FAIL {x}")
print("\n".join(out))
