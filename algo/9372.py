import sys

input = sys.stdin.read
data = input().split("\n")

T = int(data[0])  # 테스트 케이스 수
index = 1

result = []
for _ in range(T):
    if not data[index]:
        break
    N, M = map(int, data[index].split())  # 국가 수 N, 비행기 수 M
    index += M + 1  # M개의 간선을 건너뛰기
    result.append(str(N - 1))  # 최소 간선 개수는 항상 N-1

sys.stdout.write("\n".join(result) + "\n")