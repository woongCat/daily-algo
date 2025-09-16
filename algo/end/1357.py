a,b = input().strip().split()
a = a[::-1]
b = b[::-1]
res = int(a)+int(b)
res = int(str(res)[::-1])
print(res)