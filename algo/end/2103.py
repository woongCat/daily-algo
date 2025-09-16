# 이 문제는 꼭짓점에 가장 근거리를 찾아야 하는 문제다. 그리고 길이를 구해주면 된다.
# 근데 하나씩 다 찾다 보면 n!이 될수도 있으니까. 근거리를 어떻게 찾으면 효율적이지 생각해보자.
# 그럼 일단 소팅을 해서 x로 가장 근거리를 찾자 O(nlogn) 이건 감수해야 겠고 
# 거리는 유클리디언으로 구하는게 가장 가깝겠지? 맨해튼 거리찾기가 좋을려나? 근데 가까운 거를 2개 찾아야 하나?
# 그럼 2개 찾고 그 다음에도 2개 찾고 재귀적으로 가는게 빠를 수도 있겠다.

# 1) 거리행렬 풀이
# a를 기준으로 잡고 모든 점의 거리를 구하면 a기준거리로 그들이 가까운 거를 판별할 수 있나?
# 다른 점들끼리의 가까움을 판단하려면 점들 간의 모든 쌍에 대해 거리를 계산해야 합니다. 이를 **거리 행렬 (distance matrix)**이라고 합니다.
# 이런 게 있네? 그 중에서도 삼각행렬로 계산하면 되는구나

# 그래서 거리행렬을 찾았는데 그 다음은 0을 제외한 모든 list의 min을 찾으면 되나? 그럼 직교다각형의 거리를 구할수 있나?
# 직교 다각형은 맨해튼 거리래. 큰 차이가 있지는 않은 듯? 근데 문제는 맨해튼 거리로 구하는게 더 정확한 느낌

# 2) 솔팅으로 풀이
# 메모리 초과다. 거리행렬은 사용하지 못하겠다. 폐기
# 다시 그냥 솔팅해서 풀어보기로 하자
# 위에서 아래는 구하는데 아래에서 위로를 못 구한다. 폐기

# 3) 블록껍질 구현
#	•	점들을 상단 껍질과 하단 껍질로 나누어 볼록 껍질을 계산합니다.
#	•	그라함 스캔 또는 앤드루의 체인 알고리즘을 사용하여 O(N)에 실행됩니다.

import sys

input = sys.stdin.readline

def manhattan_distance(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

def convex_hull(points):
    # 점들을 x, y 순으로 정렬
    points = sorted(points)

    # 상단 껍질
    upper = []
    for p in points:
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    # 하단 껍질
    lower = []
    for p in reversed(points):
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    # 상단과 하단을 합쳐서 순환 경로 생성
    return upper[:-1] + lower[:-1]

def cross(o, a, b):
    # 벡터 OA와 OB의 외적 (CCW 계산)
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def calculate_perimeter(points):
    # 볼록 껍질 구하기
    hull = convex_hull(points)

    # 순환 경로에 따라 둘레 계산
    perimeter = 0
    for i in range(len(hull)):
        perimeter += manhattan_distance(hull[i], hull[(i + 1) % len(hull)])
    return perimeter

if __name__ == "__main__":
    n = int(input())
    points = [tuple(map(int, input().strip().split())) for _ in range(n)]
    result = calculate_perimeter(points)
    print(result)
