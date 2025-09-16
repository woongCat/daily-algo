import sys

input = sys.stdin.readline

n = int(input())
k = int(input())

for _ in range(k):
    x,y = map(int,input().strip().split())
    if x%3 == 1 or y%3==1:
        print("1")
    elif x%3 == 2 or y%3==2:
        print("2")
    elif x%3 == 0 or y%3==0:
        print("3")