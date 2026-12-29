import sys


def main():
    lines = sys.stdin.read().split("\n")
    mode = lines[0].strip()
    key = lines[1].strip()
    text = lines[2].rstrip("\r")
    sign = 1 if mode == "E" else -1
    k = 0
    out = []
    for ch in text:
        if "a" <= ch <= "z" or "A" <= ch <= "Z":
            base = ord("a") if ch.islower() else ord("A")
            shift = ord(key[k % len(key)]) - ord("a")
            out.append(chr((ord(ch) - base + sign * shift) % 26 + base))
            k += 1
        else:
            out.append(ch)
    print("".join(out))


main()
