import sys

input = sys.stdin.readline

n = int(input())
arr = [input().strip() for _ in range(n)]

for _ in range(n):
    s = arr.pop()
    if s == s[::-1]:
        print(len(s),s[(len(s)-1)//2])
        break
    elif s[::-1] in arr:
        print(len(s),s[(len(s)-1)//2])
        break