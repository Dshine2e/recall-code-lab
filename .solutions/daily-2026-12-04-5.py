import sys


def read_num(s, i):
    j = i
    while j < len(s) and s[j].isdigit():
        j += 1
    return (int(s[i:j]) if j > i else 1), j


def side_count(side):
    total = {}
    for term in side.split("+"):
        coef, i = read_num(term, 0)
        while i < len(term):
            j = i + 1
            if j < len(term) and term[j].islower():
                j += 1
            el = term[i:j]
            cnt, i = read_num(term, j)
            total[el] = total.get(el, 0) + coef * cnt
    return total


s = sys.stdin.readline().strip()
left, right = s.split("=")
L, R = side_count(left), side_count(right)
diff = []
for el in sorted(set(L) | set(R)):
    a, b = L.get(el, 0), R.get(el, 0)
    if a != b:
        diff.append(f"{el} {a} {b}")
print("\n".join(diff) if diff else "BALANCED")
