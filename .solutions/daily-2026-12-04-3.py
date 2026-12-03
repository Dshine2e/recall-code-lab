import sys

data = sys.stdin.read().split()
m = int(data[0])
names = data[1:1 + m]
n = int(data[1 + m])
votes = data[2 + m:2 + m + n]

count = {name: 0 for name in names}
invalid = 0
for v in votes:
    if v in count:
        count[v] += 1
    else:
        invalid += 1

for name in names:
    print(name, count[name])
print(invalid)
best = max(count.values())
winners = [name for name in names if count[name] == best]
if best == 0:
    print("NONE")
elif len(winners) > 1:
    print("TIE")
else:
    print(winners[0])
