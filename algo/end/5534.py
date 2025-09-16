import sys
input = sys.stdin.readline

def check_pattern(a,word):
    start_idx = [index for index,char in enumerate(word) if char == a[0]]
    for index in start_idx:
        space = 1
        while index + space * (len(a)-1) < len(word):
            pattern = word[index:index+space*len(a):space]
            if a == pattern:
                return 1
            space += 1
    return 0
                
n = int(input())
a = input().strip()
res = 0

for _ in range(n):
    word = input().strip()
    res += check_pattern(a,word)
print(res)
