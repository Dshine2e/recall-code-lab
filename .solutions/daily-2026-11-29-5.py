import sys

def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    text = []
    hist = []  # (kind, ch) kind 0 = typed, 1 = erased
    redo = []
    p = 1
    for _ in range(q):
        op = data[p]; p += 1
        if op == b"T":
            c = data[p].decode(); p += 1
            text.append(c)
            hist.append((0, c))
            redo.clear()
        elif op == b"B":
            if text:
                c = text.pop()
                hist.append((1, c))
                redo.clear()
        elif op == b"U":
            if hist:
                kind, c = hist.pop()
                if kind == 0:
                    text.pop()
                else:
                    text.append(c)
                redo.append((kind, c))
        else:
            if redo:
                kind, c = redo.pop()
                if kind == 0:
                    text.append(c)
                else:
                    text.pop()
                hist.append((kind, c))
    print("".join(text) if text else "EMPTY")

main()
