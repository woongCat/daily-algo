import sys 
input = sys.stdin.readline

n = int(input())
lst = [input().strip() for _ in range(n)]
res = []
for i in range(len(lst[0])):
    same = True
    for j in range(1,n):
        if lst[j-1][i] != lst[j][i]:
            res.append('?')
            same = False
            break
    if same:
        res.append(lst[0][i])
        
print(''.join(res))