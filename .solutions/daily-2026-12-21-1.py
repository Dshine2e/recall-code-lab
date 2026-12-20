import sys

data = sys.stdin.read().split("\n")
w = int(data[0])
words = data[1].split()

lines = []
cur = ""
for word in words:
    if not cur:
        cur = word
    elif len(cur) + 1 + len(word) <= w:
        cur += " " + word
    else:
        lines.append(cur)
        cur = word
lines.append(cur)

print(len(lines))
for line in lines:
    print(line + "." * (w - len(line)))
