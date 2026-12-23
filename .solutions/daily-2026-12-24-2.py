import sys
def mask_email(s):
    local, domain = s.split('@')
    if len(local) == 1:
        m = '*'
    elif len(local) == 2:
        m = local[0] + '*'
    else:
        m = local[0] + '*' * (len(local) - 2) + local[-1]
    return m + '@' + domain.lower()
def mask_phone(s):
    digits = [c for c in s if c.isdigit()]
    k = len(digits)
    return '*' * (k - 4) + '-' + ''.join(digits[-4:])
def main():
    lines = sys.stdin.read().split()
    n = int(lines[0])
    out = []
    for s in lines[1:1 + n]:
        out.append(mask_email(s) if '@' in s else mask_phone(s))
    print('\n'.join(out))
main()
