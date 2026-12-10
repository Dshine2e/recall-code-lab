import sys


def main():
    line = sys.stdin.readline().rstrip('\r\n')
    n = len(line)
    fields = []
    i = 0
    while True:
        if i < n and line[i] == '"':
            i += 1
            parts = []
            while True:
                j = line.find('"', i)
                parts.append(line[i:j])
                if j + 1 < n and line[j + 1] == '"':
                    parts.append('"')
                    i = j + 2
                else:
                    i = j + 1
                    break
            fields.append(''.join(parts))
        else:
            j = line.find(',', i)
            if j == -1:
                j = n
            fields.append(line[i:j])
            i = j
        # 지금 i 는 쉼표이거나 줄 끝
        if i >= n:
            break
        i += 1
    out = [str(len(fields))]
    for f in fields:
        out.append(f if f else '(empty)')
    sys.stdout.write('\n'.join(out) + '\n')


main()
