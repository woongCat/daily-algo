import sys

input = sys.stdin.readline

n = int(input())
d = {}
work_hour = [4,6,4,10]
for _ in range(n):
    for h in work_hour:
        arr = input().split()
        for s in arr:
            if s != '-':
                if d.get(s):
                    d[s] += h
                else:
                    d[s] = h
if d:
    differ = max(d.values()) - min(d.values())
    if differ > 12:
        print("No")
    else:
        print("Yes")
else:
    print("Yes")
