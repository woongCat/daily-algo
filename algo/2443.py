n = int(input())

for i in range(n):
    stars = "*" * (2 * (n - i) - 1)  # 별 개수 계산
    width = 2 * n - i - 1  # 전체 폭 계산
    print(stars.rjust(width))  # center()를 사용해 가운데 정렬