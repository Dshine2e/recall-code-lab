import sys


def main():
    data = sys.stdin.buffer.read().split()
    t, s = int(data[0]), int(data[1])
    solved = [0] * (t + 1)
    penalty = [0] * (t + 1)
    last = [0] * (t + 1)
    wrong = {}
    done = set()
    idx = 2
    for _ in range(s):
        tm = int(data[idx]); team = int(data[idx + 1]); prob = data[idx + 2]; res = data[idx + 3]
        idx += 4
        key = (team, prob)
        if key in done:
            continue
        if res == b"AC":
            done.add(key)
            solved[team] += 1
            penalty[team] += tm + 20 * wrong.get(key, 0)
            last[team] = tm
        else:
            wrong[key] = wrong.get(key, 0) + 1
    order = sorted(range(1, t + 1), key=lambda i: (-solved[i], penalty[i], last[i], i))
    out = []
    rank = 0
    prev = None
    for pos, i in enumerate(order, 1):
        cur = (solved[i], penalty[i], last[i])
        if cur != prev:
            rank = pos
            prev = cur
        out.append(f"{rank} {i} {solved[i]} {penalty[i]}")
    sys.stdout.write("\n".join(out) + "\n")


main()
