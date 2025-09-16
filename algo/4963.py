import sys

input = sys.stdin.readline
    
def make_adj_list(w,h,island_map):
    # 간선을 체크, 인접 리스트 저장
    # 노드 개수만큼 빈 리스트 생성 (1D 인덱스 변환을 고려)
    adj_lst = [[] for _ in range(h * w+1)] 

    # 8방향 이동 (상, 하, 좌, 우, 대각선)
    directions = [(-1, -1), (-1, 0), (-1, 1),  # 왼쪽 위, 위, 오른쪽 위
                  (0, -1),         (0, 1),  # 왼쪽, 오른쪽
                  (1, -1), (1, 0), (1, 1)]  # 왼쪽 아래, 아래, 오른쪽 아래

    for i in range(h):
        for j in range(w):
            if island_map[i][j] == 1:
                node_index = i*w + j
                for d in directions:
                    ni, nj = i + d[0], j + d[1] # 새로운 장소 만들기
                    
                    if 0 <= ni < h and 0 <= nj < w and island_map[ni][nj] == 1:
                        neighbor_index = ni * w + nj
                        adj_lst[node_index].append(neighbor_index)
                            
    print(adj_lst)
    return adj_lst
    
def dfs(adj_list):
    # 방문한 노드를 추적하는 리스트 (False: 방문하지 않음, True: 방문함)
    visited = [False] * len(adj_list)
    graph_count = 0
    
    for i in range(len(visited)):  # 0부터 시작
        if not visited[i]:
            dfs_utils(adj_list, i, visited)
            if adj_list[i]:
                graph_count += 1
    
    return graph_count

def dfs_utils(adj_list, visit_num, visited):
    # 현재 노드를 방문 처리
    visited[visit_num] = True
        
    # 현재 노드의 인접 노드들을 가져옴
    for node in adj_list[visit_num]:
        if not visited[node]:  # 방문하지 않은 노드만 탐색
            dfs_utils(adj_list, node, visited)

def check_island_number(w,h):
    # 지도 저장    
    island_map = []
    for _ in range(h): # 인접 행렬 저장
        island_map.append(list(map(int,input().split())))
        
    # print(f"island_map : {island_map}")
    adj_lst = make_adj_list(w,h,island_map)
    print(dfs(adj_lst))

if __name__ == "__main__":
    while True:
        w,h = map(int,input().split()) # 넓이와 높이를 체크
        if w == 0 and h == 0:
            break
    
        check_island_number(w,h)