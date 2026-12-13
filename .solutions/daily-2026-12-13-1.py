import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    beats = {"R": "S", "S": "P", "P": "R"}
    score = [0, 0, 0]
    out = []
    for i in range(n):
        hands = data[1 + i]
        kinds = set(hands)
        if len(kinds) != 2:
            out.append("0")
            continue
        a, b = sorted(kinds)
        win = a if beats[a] == b else b
        winners = [j + 1 for j in range(3) if hands[j] == win]
        for w in winners:
            score[w - 1] += 1
        out.append(" ".join(map(str, winners)))
    out.append(" ".join(map(str, score)))
    print("\n".join(out))

main()
