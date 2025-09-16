import sys
input = sys.stdin.readline

n,k = map(int,input().split())
arr = list(map(int,input().split()))
sort_arr = arr.copy()
c = 0

for i in range(1,n):
    x = arr[i]
    loc = i-1
    
    while 0 <= loc and x < sort_arr[loc]:
        sort_arr[loc+1] = sort_arr[loc]
        loc -= 1
        c += 1
        if c == k:
            print(*sort_arr)
            exit()
    if loc + 1 != i:
        sort_arr[loc + 1] = x
        c += 1
        if c == k:
            print(*sort_arr)
            exit()
if c < k:
    print(-1)