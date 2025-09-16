import sys

input = sys.stdin.readline

n, k = map(int,input().split())
disable = []
for _ in range(n):
    disable.append(list(map(int,input().split())))
dron_pos = [0,0]
acts = input().strip()
for act in acts:
    x = y = 0
    if act == 'U':
        y += 1
    elif act == 'D':
        y -= 1
    elif act == 'R':
        x += 1
    elif act == 'L':
        x -= 1
    dron_pos[0] += x
    dron_pos[1] += y 
    if dron_pos in disable:
        dron_pos[0] -= x
        dron_pos[1] -= y 
        
print(*dron_pos)