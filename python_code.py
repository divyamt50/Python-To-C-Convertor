import math

N = 50_000_000

total = 0.0

for i in range(1, N + 1):
    x = i * 0.000001

    total += (
        math.sin(x)
        * math.cos(x)
        + math.sqrt(x)
        + math.log(x + 1)
        + x * x
    )

print(total)