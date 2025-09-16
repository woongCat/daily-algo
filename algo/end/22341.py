import sys
input = sys.stdin.readline

N, C = map(int,input().split())

W,H = N,N
for i in range(C):
    x,y = map(int,input().split())
    if x >= W or y >= H: # x와 y 모두 가로와 세로 이상일 때는 넘김
        continue
    else:
        if x*H >= W*y: # 가로로 짤랐을 때 면적이 세로로 짤랐을 때의 면적 이상이면 
            W,H = x,H # 가로점을 바꿔줌
        else:
            W,H = W,y # 그 외는 세로점을 바꿔줌

print(W * H)