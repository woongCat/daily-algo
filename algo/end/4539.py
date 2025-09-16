import sys 

input = sys.stdin.readline

n = int(input())
for _ in range(n):
    x = list(map(int,list(input().strip())))[::-1]
    # 한 단어가 5이상이라면 그 다음 단어에 1 추가
    for i in range(len(x)-1):
        if x[i] >= 5:
            x[i+1] += 1
        x[i] = 0
    x = ''.join(list(map(str,x))[::-1])
    print(x)