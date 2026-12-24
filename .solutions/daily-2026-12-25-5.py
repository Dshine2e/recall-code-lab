import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    prices = data[1:1 + n]
    st_price = []
    st_span = []
    st_min = []
    out = []
    for raw in prices:
        p = int(raw)
        span = 1
        low = p
        while st_price and st_price[-1] <= p:
            st_price.pop()
            span += st_span.pop()
            m = st_min.pop()
            if m < low:
                low = m
        st_price.append(p)
        st_span.append(span)
        st_min.append(low)
        out.append(f"{span} {p - low}")
    sys.stdout.write("\n".join(out) + "\n")


main()
