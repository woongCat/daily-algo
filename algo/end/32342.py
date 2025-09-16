import sys
input = sys.stdin.readline
n = int(input())

for _ in range(n):
    S = input().strip()
    S = S.replace('W',"WW")
    print(S.count("WOW"))
    
# WOWOWWOW >> WWOWWOWWWWOWW