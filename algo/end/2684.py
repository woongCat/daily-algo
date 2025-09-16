import sys

input = sys.stdin.readline

n = int(input())

for _ in range(n):
    s = input().strip()
    d = {
    'TTT': 0,
    'TTH': 0,
    'THT': 0,
    'THH': 0,
    'HTT': 0,
    'HTH': 0,
    'HHT': 0,
    'HHH': 0,
    }
    for i in range(0,38):
        sequence = s[i:i+3]
        d[sequence] += 1
    print(*d.values())