import sys

input = sys.stdin.readline

n = int(input())
result = 0

# 리스트의 개수는 return 조건이 될 수 없다.

def 좋은_단어_찾기(word: str):
    lst = [word[0]]
    for i in range(1, len(word)):
        # [A] + A or [B] + B
        # [A, B] + B or [B, A] + A
        if lst and lst[-1] == word[i]:
            lst.pop()
        # []+ A or B, [A] + B, [B] + A 일 때
        # [A, B] + A, [B, A] + B 일 때
        else:
            lst.append(word[i])
    # 쌍이 안 이뤄진 경우, A와 B의 개수가 안 맞는 경우 좋은 단어 아님
    if lst:
        return 0
    # 리스트가 3개 이상 안 넘는 경우, 값이 안 남은 경우
    else:
        return 1


for i in range(n):
    word = input().strip()
    result += 좋은_단어_찾기(word)

print(result)
