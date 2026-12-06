def main():
    n, c = map(int, input().split())
    tank = c
    overflow = 0
    short_days = 0
    short_amount = 0
    for _ in range(n):
        r, u = map(int, input().split())
        tank += r
        if tank > c:
            overflow += tank - c
            tank = c
        if tank < u:
            short_days += 1
            short_amount += u - tank
            tank = 0
        else:
            tank -= u
    print(tank)
    print(overflow)
    print(short_days, short_amount)


main()
