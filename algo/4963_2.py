import sys

sys.setrecursionlimit(100000)
input = sys.stdin.readline

def make_adj_lst(w,h, island_map):
    adj_lst = [[] for _ in range(h * w)] 
    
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
    return adj_lst
                        
def dfs(w,h,adj_lst):
    visited = [False]* len(adj_lst)
    count = 0
    
    for visit_num in range(len(visited)):
        if not visited[visit_num]:
            if island_map[visit_num//w][visit_num%w] == 1:
                count += 1
            dfs_utils(visit_num,visited,adj_lst)
    return count
            
            
def dfs_utils(visit_num,visited,adj_lst):
    visited[visit_num] = True
    
    for node in adj_lst[visit_num]:
        if not visited[node]:
            dfs_utils(node,visited, adj_lst)
            
if __name__ == "__main__":
    while True:
        w,h = map(int,input().split())
        
        if w == 0 and h == 0:
            break
        
        island_map = []
        for _ in range(h):
            island_map.append(list(map(int,input().split())))

        adj_lst = make_adj_lst(w,h,island_map)
        print(dfs(w,h,adj_lst))
    