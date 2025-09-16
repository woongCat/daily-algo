import sys

input = sys.stdin.readline

p,k = map(int,input().split())

# 소수 구하기
n = min(p,1000000)
arr = [0,0] + [1] * (n-1)
for i in range(2, int(n**0.5) +1):
    for j in range(i*2, n+1, i):
        arr[j] = 0

# 암호키가 제대로 되어있는지 확인
end = False
for i in range(len(arr)):
    if arr[i] == 1 and p%i == 0:
        if i < k:
            print("BAD",i)
            end = True
            break
        else:
            print("GOOD")
            end = True
            break
if not end:
    print("GOOD")