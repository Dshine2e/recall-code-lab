import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    p = list(map(int, data[1:1 + n]))
    siding = []
    nxt = 1          # 아직 들어오지 않은 가장 작은 차량 번호
    tallest = 0
    for k, want in enumerate(p, start=1):
        while nxt <= want:
            siding.append(nxt)
            nxt += 1
        tallest = max(tallest, len(siding))
        if not siding or siding[-1] != want:
            print("NO")
            print(k)
            return
        siding.pop()
    print("YES")
    print(tallest)

main()
