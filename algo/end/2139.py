from datetime import datetime
import sys

input = sys.stdin.readline

while True:
    a, b, c = map(int,input().strip().split())
    if a == 0 and b == 0 and c == 0:
        break
    last_day = datetime(c,b,a)
    first_day = datetime(c,1,1)
    diff = last_day - first_day
    print(diff.days+1)