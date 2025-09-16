import sys

input = sys.stdin.readline

n = int(input())
count = 0
for _ in range(n):
    s = input().strip()
    if int(s[2:]) <= 90:
        count += 1
        
print(count)