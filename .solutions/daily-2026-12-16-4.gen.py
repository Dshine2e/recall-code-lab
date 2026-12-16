import random

random.seed(2026121604)
n = 200000
mods = ["".join(random.choice("abcdefghij") for _ in range(random.randint(2, 6))) + random.choice(["", ".db", ".api", "_v2"]) for _ in range(800)]
words = ["ERROR", "timeout:", "[retry]", "INFO", "a:b", "x", "ok", "WARN:", "user=7", "path:/x/y"]
lines = [str(n)]
t = 0
for _ in range(n):
    t = min(t + random.randint(0, 1), 86399)
    lvl = random.choice(["INFO", "INFO", "WARN", "ERROR"])
    msg = " ".join(random.choice(words) for _ in range(random.randint(1, 6)))
    lines.append(f"[{t // 3600:02d}:{t // 60 % 60:02d}:{t % 60:02d}] {lvl} {random.choice(mods)}: {msg}")
print("\n".join(lines))
