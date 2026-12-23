import sys
def key_of(s):
    parts = []
    i = 0
    n = len(s)
    while i < n:
        j = i
        if s[i].isdigit():
            while j < n and s[j].isdigit():
                j += 1
            parts.append((0, int(s[i:j]), ''))
        else:
            while j < n and not s[j].isdigit():
                j += 1
            parts.append((1, 0, s[i:j].lower()))
        i = j
    return (parts, s)
def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    names = data[1:1 + n]
    names.sort(key=key_of)
    sys.stdout.write('\n'.join(names) + '\n')
main()
