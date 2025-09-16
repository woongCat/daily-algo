n = int(input())

count = 0
for a in range(1, n-1):
    for b in range(1, n-a):
        c = n - a - b
        if c <= 0:
            continue
        if a >= b + 2 and c % 2 == 0:
            count += 1

print(count)
