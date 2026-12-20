import random

# '?' 가 많을수록 짝이 될 수 있는 k 가 많아져 가장 오래 걸린다
random.seed(9)
print("".join(random.choice("????([{)]}") for _ in range(300)))
