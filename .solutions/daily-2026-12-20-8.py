import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = list(map(int, data[1:1 + n]))
    uniq = sorted(set(a), reverse=True)
    grade = {v: i + 1 for i, v in enumerate(uniq)}
    # 등수: 자기보다 큰 사람 수 + 1 → 내림차순 정렬에서 처음 나온 위치
    srt = sorted(a, reverse=True)
    first = {}
    for i, v in enumerate(srt):
        if v not in first:
            first[v] = i + 1
    out = [str(len(uniq))]
    for v in a:
        out.append(f"{grade[v]} {first[v]}")
    sys.stdout.write("\n".join(out) + "\n")


main()
