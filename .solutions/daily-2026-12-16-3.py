import sys

def main():
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    wrong = {}
    total = {}
    for i in range(n):
        w, r = data[2 + 2 * i], data[3 + 2 * i]
        if w not in total:
            total[w] = 0
            wrong[w] = 0
        total[w] += 1
        if r == "X":
            wrong[w] += 1
    words = list(total)
    print(len(words), sum(1 for w in words if wrong[w] == 0))
    order = {w: i for i, w in enumerate(words)}
    pick = [w for w in words if wrong[w] >= k]
    pick.sort(key=lambda w: (-wrong[w], order[w]))
    if not pick:
        print("NONE")
    for w in pick:
        print(w, wrong[w], total[w])

main()
