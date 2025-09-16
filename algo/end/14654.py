# 가위 1 바위 2 보 3
import sys

input = sys.stdin.readline

def win_count(a,b,rcp,n):
    max_count = 0
    current_count = 0
    current_player = None
    
    for i in range(n):
        if rcp[a[i]] == b[i]: # A가 이기는 경우
            if current_player == "A":
                current_count += 1
            else:
                current_count = 1
                current_player = "A"
        elif rcp[b[i]] == a[i]: ## B가 이기는 경우
            if current_player == "B":            
                current_count += 1
            else:
                current_count = 1
                current_player = "B"
        else: # 비기는 경우 새로 출전한 사람이 승리한 것으로 간주
            current_count = 1
            if current_player == "A":
                current_player = "B"
            else:
                current_player = "A"
        max_count = max(max_count, current_count)
    return max_count

if __name__ == "__main__":
    n = int(input().strip())
    rcp = {"1":"3","2":"1","3":"2"}

    a = input().strip().split()
    b = input().strip().split()
    
    print(win_count(a,b,rcp,n))