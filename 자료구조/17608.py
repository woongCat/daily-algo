import sys

input = sys.stdin.readline

n = int(input())

arr = [int(input()) for _ in range(n)]
max_value = arr.pop()
result = 1

while arr:
    # 앞보다 크거나 가장 큰 값보다 큰 값 
    if arr[-1] > max_value:
        result += 1
    last = arr.pop()
    max_value = max(last,max_value)
    
print(result)