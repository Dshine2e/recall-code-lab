import sys


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    people = []
    for i in range(n):
        name = data[1 + 2 * i]
        score = int(data[2 + 2 * i])
        people.append((score, i, name))
    people.sort(key=lambda p: (-p[0], p[1]))
    out = []
    rank = 0
    for k, (score, _, name) in enumerate(people):
        if k == 0 or score != people[k - 1][0]:
            rank = k + 1
        out.append(f"{rank} {name} {score}")
    print("\n".join(out))


main()
