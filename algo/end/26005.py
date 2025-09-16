n = int(input())
square = n**2
if n == 1:
    print(0)
else:
    if n%2 == 0:
        res = square//2
    else:
        res = square//2 +1

    print(res)