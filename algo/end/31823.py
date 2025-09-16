import sys

input = sys.stdin.readline

n,k = map(int,input().split())
res = []
res_set = set()

for _ in range(n):
    arr = input().split()
    name = arr[-1]
    strick = set(''.join(arr[:-1]).split('*'))
    max_strick = max([len(i) for i in strick])
    res_set.add(max_strick)
    # * .
    res.append((max_strick, name))
    
print(len(res_set))
for strick in res:
    print(*strick)