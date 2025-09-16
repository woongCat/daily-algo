import sys

input = sys.stdin.readline

n = int(input())

res_dict = dict()
for _ in range(n):
    s, i, d = input().strip().split()
    push = s[int(d)-1]
    i = int(i)
    if push.isnumeric():
        res_dict[i] = push
    else:
        res_dict[i] = push.upper()
    
order = sorted(res_dict.keys())
for i in order:
    print(res_dict[i], end='')