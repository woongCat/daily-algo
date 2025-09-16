import sys

input = sys.stdin.readline

n = int(input())
a = 1
for _ in range(n):
    x,y = map(int,input().split())
    if a == x:
        a = y
    elif a == y:
        a = x
print(a)