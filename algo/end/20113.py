import sys

input = sys.stdin.readline

n = int(input())
arr = map(int, input().split())
d = dict()

for i in arr:
    if i in d:
        d[i] += 1
    else:
        if i != 0:
            d[i] = 1

max_num = max(d.values())
if list(d.values()).count(max_num) > 1:
    print('skipped') 
else:
    for key, value in d.items():
        if value == max_num:
            print(key)  
            break