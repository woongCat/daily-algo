import sys
input = sys.stdin.readline

L = int(input())
arr = sorted(map(int,input().split()))
n = int(input())

arr = [0] + arr + [1001]

if n in arr:
    print(0)
else:
    for i in range(1,L+2): # 최솟값 최대값 구하기
        if arr[i] > n and n > arr[i-1]:
            u = arr[i]
            d = arr[i-1]
            break
    print((n-d)*(u-n) -1 )
