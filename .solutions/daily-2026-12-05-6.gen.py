import random

random.seed(6120526)
Q = 200000
LIMIT = 1000000
lines = []
used = 0
names = ["a", "b", "x1", "doc", "src", "z9"]
for k in range(Q):
    remain = LIMIT - used - (Q - k - 1) * 1  # 남은 명령마다 최소 1글자는 남겨 두기
    r = random.random()
    if k == Q - 1:
        path = "/"
    elif r < 0.55:
        path = "/".join(random.choice(names) for _ in range(random.randint(1, 3)))
    elif r < 0.8:
        path = "/".join(random.choice(["..", ".", "", "a"]) for _ in range(random.randint(1, 3))) or "."
    elif r < 0.98:
        path = "../" * random.randint(0, 2) + "q"
    else:
        path = "/" + random.choice(names)
    if len(path) > remain:
        path = "."
    used += len(path)
    lines.append("cd " + path)
# 마지막 명령으로 깊은 곳을 남기기 위해 끝부분을 긴 상대 경로로 바꿈
lines[-1] = "cd " + "/".join(["k"] * 2000)
print(Q)
print("\n".join(lines))
