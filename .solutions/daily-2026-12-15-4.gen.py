import random

random.seed(2026121504)
n = 200000
end = 10**9
users = ["u" + format(i, "x") + random.choice("abcxyz") for i in range(40000)]
out_now = {}
events = []
t = 0
while len(events) < n:
    t += random.randint(0, 9000)
    who = random.choice(users)
    if who in out_now:
        events.append(f"{t} {who} IN")
        del out_now[who]
    else:
        events.append(f"{t} {who} OUT")
        out_now[who] = t
print(n, end)
print("\n".join(events))
