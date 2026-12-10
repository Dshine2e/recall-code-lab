DAYS = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def is_leap(y):
    return y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)


def day_number(s):
    y, m, d = map(int, s.split('-'))
    month_len = [31, 29 if is_leap(y) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    n = 0
    for yy in range(2000, y):
        n += 366 if is_leap(yy) else 365
    n += sum(month_len[:m - 1]) + d
    return n


today, wd = input().split()
target = input().strip()
diff = day_number(target) - day_number(today)
w0 = DAYS.index(wd)
print("D-DAY" if diff == 0 else f"D-{diff}")
print(DAYS[(w0 + diff) % 7])
weekend = 0
for k in range(1, diff):
    if (w0 + k) % 7 >= 5:
        weekend += 1
print(weekend)
