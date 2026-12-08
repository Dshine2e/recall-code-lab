import sys

def main():
    data = sys.stdin.read().split()
    d = int(data[0])
    w = data[1]
    n = int(data[2])
    cars = data[3:3 + n]
    picked = []
    if w not in ("SAT", "SUN"):
        for car in cars:
            if car[0] == "E":
                continue
            if int(car[-1]) % 2 != d % 2:
                picked.append(car)
    print(len(picked))
    for car in picked:
        print(car)

main()
