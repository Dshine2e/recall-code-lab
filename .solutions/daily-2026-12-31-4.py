import sys


def main():
    data = sys.stdin.buffer.read().split()
    L, P, K, T = int(data[0]), int(data[1]), int(data[2]), int(data[3])
    jump = [int(v) for v in data[4:4 + L]]
    dice = data[4 + L:4 + L + T]
    pos = [0] * (P + 1)
    laps = [0] * (P + 1)
    occ = [0] * L  # 칸 0 이 아닌 칸에 선 말 번호 (0 이면 빈 칸)
    captures = 0
    winner = None
    for t in range(T):
        me = t % P + 1
        cur = pos[me]
        if cur != 0:
            occ[cur] = 0
        cur += int(dice[t])
        if cur >= L:
            cur -= L
            laps[me] += 1
        j = jump[cur]
        if j:
            cur += j
            if cur >= L:
                cur -= L
                laps[me] += 1
        pos[me] = cur
        if laps[me] >= K:
            winner = (me, t + 1)
            break
        if cur != 0:
            other = occ[cur]
            if other:
                pos[other] = 0
                captures += 1
            occ[cur] = me
    out = []
    out.append("NONE" if winner is None else f"WIN {winner[0]} {winner[1]}")
    out.append(str(captures))
    for p in range(1, P + 1):
        out.append(f"{pos[p]} {laps[p]}")
    sys.stdout.write("\n".join(out) + "\n")


main()
