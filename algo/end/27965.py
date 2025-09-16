import sys

input = sys.stdin.readline

n,k = map(int,input().split())

mod = 0
for i in range(1,n+1):
    s = str(i)
    for j in s:
        mod = (mod * 10 + int(j)) % k
    
print(mod)