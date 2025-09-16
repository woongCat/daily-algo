# n = int(input())

# for _ in range(n):
#     t = int(input())
#     adj_lst = [0] + list(map(int,input().strip().split()))
#     count = 0
#     for i in range(1,t+1):
#         # 순환하는 대로 가고 싶으니 현재 값을 지정함
#         now_num = i
#         if adj_lst[i]: # 값이 0이라면 순환하면 안 됨
#             while True: # 순환 함
#                 next_num = adj_lst[now_num] # 다음 값을 가져오고
#                 adj_lst[now_num] = 0 # 현재 값은 0이 됨
#                 if next_num == 0: # 만약 다음값이 0 이라면 순환 끝 종료
#                     count += 1
#                     break
#                 # 만약 순환 종료 되지 않으면 다음 값이 현재 값이 되고 순환함
#                 now_num = next_num
#     print(count)
    
n = int(input())

for _ in range(n):
    t = int(input())
    adj_lst = [0] + list(map(int,input().strip().split()))
    visited = [0] * (t+1)
    count = 0
    for i in range(1,t+1):
        # 순환하는 대로 가고 싶으니 현재 값을 지정함
        now_num = i
        if visited[i] == 0:
            while True: # 방문하지 않았다면 순환함
                next_num = adj_lst[now_num] # 방문할 장소 기록
                visited[now_num] = 1 # 현재는 방문한 걸로 기록
                if visited[next_num] == 1:
                    count += 1
                    break
                # 만약 순환 종료 되지 않으면 다음 값이 현재 값이 되고 순환함
                now_num = next_num
    print(count)