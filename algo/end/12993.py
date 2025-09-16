x,y = sorted(map(int,input().split()))

dot = [(0,0)]
k = 0

if (x,y) == (0,0):
    print(1)
    exit()

while True:
    temp = set()
    for d in dot:
        if (d[0] + 3**k) < x+1:
            temp.add((d[0] + 3**k, d[1])) # 가능한 값 더하기
        if (d[1] + 3**k) < y+1:
            temp.add((d[0], d[1] + 3**k)) # 가능한 값 더하기
    if not temp:
        print(0)
        break
    else:
        if (x,y) in temp:
            print(1)
            break
        else:
            dot = list(temp)
            k += 1