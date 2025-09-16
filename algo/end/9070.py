import sys

input = sys.stdin.readline

T = int(input().strip())
for _ in range(T):
    n = int(input().strip())
    min_per = float('inf')
    res = 0
    for i in range(n):
        w,c = map(int,input().strip().split())
        per_g = c/w
        if min_per > per_g:
            res = c
            min_per = min(min_per, per_g)
        if min_per == per_g:
            if res > c:
                res = c
    print(res)