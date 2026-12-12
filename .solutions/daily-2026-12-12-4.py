import sys


def main():
    data = sys.stdin.buffer.read().split()
    k = int(data[0])
    rank = {}
    for i in range(k):
        rank[data[1 + i]] = i
    idx = 1 + k
    n = int(data[idx]); idx += 1
    teams = []
    for _ in range(n):
        name, genre, votes, t = data[idx], data[idx + 1], int(data[idx + 2]), data[idx + 3]
        idx += 4
        if genre in rank:
            g = (0, rank[genre], b"")
        else:
            g = (1, 0, genre)
        teams.append((g, -votes, t, name))
    teams.sort()
    sys.stdout.write("\n".join(x[3].decode() for x in teams) + "\n")


main()
