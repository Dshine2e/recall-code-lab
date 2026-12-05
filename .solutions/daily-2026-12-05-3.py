keys = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
where = {" ": ("0", 1)}
for d in range(2, 10):
    for k, ch in enumerate(keys[d]):
        where[ch] = (str(d), k + 1)

s = input()
out = []
prev = ""
presses = 0
for ch in s:
    btn, times = where[ch]
    if btn == prev:
        out.append("_")
    out.append(btn * times)
    presses += times
    prev = btn
print("".join(out))
print(presses)
