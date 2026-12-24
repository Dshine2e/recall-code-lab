import random
random.seed(202612258)
N = 200000
# 값 종류를 적당히 줄여 같은 줄이 많이 생기게 한다(좌표는 서로 다름)
xv = random.sample(range(-1000000000, 1000000001), 700)
yv = random.sample(range(-1000000000, 1000000001), 900)
pts = set()
while len(pts) < N:
    pts.add((random.choice(xv), random.choice(yv)))
pts = list(pts)
random.shuffle(pts)
print(N)
print("\n".join(f"{a} {b}" for a, b in pts))
