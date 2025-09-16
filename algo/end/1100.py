import sys

input = sys.stdin.readline

count = 0

for i in range(8):
    arr = list(input().strip())
    if i%2 == 0:
        for j in range(0,8,2):
            if arr[j] == "F":
                count += 1
    else:
        for j in range(1,8,2):
            if arr[j] == "F":
                count += 1
print(count)
        
        
