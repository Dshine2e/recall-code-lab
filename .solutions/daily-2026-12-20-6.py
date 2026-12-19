import sys


def main():
    data = sys.stdin.read().split()
    q = int(data[0])
    text = []
    undo = []
    redo = []
    wasted = 0
    i = 1
    for _ in range(q):
        cmd = data[i]
        i += 1
        if cmd == "TYPE":
            c = data[i]
            i += 1
            text.append(c)
            undo.append(("T", c))
            redo = []
        elif cmd == "DEL":
            if not text:
                wasted += 1
                continue
            c = text.pop()
            undo.append(("D", c))
            redo = []
        elif cmd == "UNDO":
            if not undo:
                wasted += 1
                continue
            op = undo.pop()
            if op[0] == "T":
                text.pop()
            else:
                text.append(op[1])
            redo.append(op)
        else:  # REDO
            if not redo:
                wasted += 1
                continue
            op = redo.pop()
            if op[0] == "T":
                text.append(op[1])
            else:
                text.pop()
            undo.append(op)
    print("".join(text) if text else "EMPTY")
    print(wasted)


main()
