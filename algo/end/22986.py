import sys
input = sys.stdin.readline

n = int(input())

for _ in range(n):
    a,b = map(int,input().split())
    if b >= a:
        res = a * (a+1) * 2
    else:
        tmp = a - b -1
        res = 2*(a+1)*a - 2*(tmp+1)*tmp
    print(res)

