import sys

input = sys.stdin.readline

n = int(input())
a = list(input().strip())

k = int(input())
b_list = [list(input().strip()) for _ in range(k)]
win_dict = {"R":"S", "S":"P", "P":"R"}

# 현재 점수 계산
current_score = 0
for i in range(n):
    a_move = a[i]
    for b in b_list:
        if a_move == b[i]:  # 비기는 경우
            current_score += 1
        elif win_dict[a_move] == b[i]:  # 이기는 경우
            current_score += 2
        # 지는 경우는 점수를 더하지 않음

# 최대 점수 계산
max_score = 0
for i in range(n):
    round_scores = {"R": 0, "S": 0, "P": 0}
    for b in b_list:
        for choice in ["R", "S", "P"]:
            if choice == b[i]:  # 비기는 경우
                round_scores[choice] += 1
            elif win_dict[choice] == b[i]:  # 이기는 경우
                round_scores[choice] += 2
            # 지는 경우는 점수를 더하지 않음
    max_score += max(round_scores.values())

# 결과 출력
print(current_score)
print(max_score)