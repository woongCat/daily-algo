T = int(input())

for _ in range(T):
    a,b = map(int,input().split())
    if a >= 12 and b >= 4:
        print(b*11 + 4)
    else:
        print(-1)