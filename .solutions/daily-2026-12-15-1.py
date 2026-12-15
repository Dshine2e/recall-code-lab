import sys

s = sys.stdin.readline().rstrip('\n')
left = set("qwertasdfgzxcvb")
hands = ['L' if ch in left else 'R' for ch in s if ch != ' ']
lc = hands.count('L')
rc = len(hands) - lc
switches = 0
best_len, best_hand = 0, ''
run = 0
for i, h in enumerate(hands):
    if i > 0 and hands[i - 1] != h:
        switches += 1
        run = 0
    run += 1
    if run > best_len:
        best_len, best_hand = run, h
print(lc, rc)
print(switches)
print(best_len, best_hand)
