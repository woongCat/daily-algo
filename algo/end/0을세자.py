n = int(input())

# 그냥 0을 세자!

for _ in range(n):
    a, b = map(int,input().split())
    res = 0
    for i in range(a,b+1):
        num = str(i)
        for s in num:
            if s == '0':
                res += 1
    print(res)