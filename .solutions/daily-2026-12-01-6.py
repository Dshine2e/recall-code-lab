import sys

def main():
    data = sys.stdin.buffer.read().split()
    n, t = int(data[0]), int(data[1])
    iv = sorted((int(data[2 + 2 * i]), int(data[3 + 2 * i])) for i in range(n))
    covered = 0
    cnt = 0
    i = 0
    while covered < t:
        far = covered
        while i < n and iv[i][0] <= covered:
            if iv[i][1] > far:
                far = iv[i][1]
            i += 1
        if far == covered:
            print(-1)
            return
        covered = far
        cnt += 1
    print(cnt)

main()
