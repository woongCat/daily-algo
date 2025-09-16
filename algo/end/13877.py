import sys

input = sys.stdin.readline

n = int(input())
for _ in range(n):
    a,b = input().strip().split()
    try:
        print(a, int(b,8), int(b), int(b,16))
    except:
        print(a, 0, int(b), int(b,16))