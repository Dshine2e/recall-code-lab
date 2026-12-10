import random
random.seed(91210)
n = 200
print(n)
print(''.join(random.choice('ab') for _ in range(n)))
