import sys


def main():
    data = sys.stdin.read().split()
    pos = 0
    n, m = int(data[0]), int(data[1])
    pos = 2
    price, stock = [0] * (n + 1), [0] * (n + 1)
    for i in range(1, n + 1):
        price[i], stock[i] = int(data[pos]), int(data[pos + 1])
        pos += 2
    money = 0
    total = 0
    out = []
    for _ in range(m):
        cmd = data[pos]
        pos += 1
        if cmd == "COIN":
            x = int(data[pos])
            pos += 1
            if money + x > 5000:
                out.append(f"REJECT {x}")
            else:
                money += x
        elif cmd == "PUSH":
            k = int(data[pos])
            pos += 1
            if stock[k] == 0:
                out.append("SOLD OUT")
            elif money < price[k]:
                out.append(f"NEED {price[k] - money}")
            else:
                money -= price[k]
                stock[k] -= 1
                total += price[k]
                out.append(f"OK {money}")
        else:
            out.append(f"RETURN {money}")
            money = 0
    out.append(f"TOTAL {total} {money}")
    print("\n".join(out))


main()
