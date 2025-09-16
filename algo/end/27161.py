# 기본적인 룰은 time + 1 13시는 다시 1시로 바꿔줘야 함
# 처음으로 고려할 것 HOURGLASS일 때, 다음부터 역행 진행
# 두번째로 고려할 것 time + 1 과 same_nume일 때 YES 출력할 준비
# 3번째로 고려할 것 1번과 2번이 동시에 일어날 때 NO 출력하고 다시 정진행할 준비 

# 해보니 역행이 아닐때와 역행일 때로 구별하는게 좋을 거 같음. 
# 왜냐하면 reverse == False일때가 처음조건과 두번째 조건에서 중복이 일어나고 reverse == True일 때와 행동이 구별이 됨

# 다시 고쳐보니 S == "HOURGLASS" 일 때로 묶는게 더 좋아보임
# 이게 더 많은 상황을 발생시키고 있음. 근데 다시 고칠 때 HOURGLASS가 조건일 경우 분기가 너무 많이 생겨서 reverse를 기준으로 하는게 더 쉬울 거 같음
# 결과적으로 고정시키기로 함

# 그리고 continue로 중복 안되게 하는게 좋을 거 같음

import sys

input = sys.stdin.readline

n = int(input())
time = 0
straight = True

def check_time(time):
    if time == 13:
        time = 1
    if time == 0:
        time = 12
    return time

for _ in range(n):
    S,X = input().strip().split()
    X = int(X)
    same_num = False
    
    if straight: # 정방향 일 때 
        time = check_time(time+1)
        if S == "HOURGLASS" and X == time: # 조건 3
            print(f"{time} NO")
            continue
        if S == "HOURGLASS": # 조건 1
            straight = False
        elif X == time: # 조건 2
            same_num = True
    else: # 역방향 일 때
        time = check_time(time-1)
        if S == "HOURGLASS" and X == time: # 조건 3
            print(f"{time} NO")
            continue
        if S == "HOURGLASS": # 조건 1
            straight = True
        elif X == time: # 조건 2
            same_num = True
    if same_num:
        print(f"{time} YES")
    else:
        print(f"{time} NO")
        
    
