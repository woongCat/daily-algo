import sys
sys.setrecursionlimit(1000000)
input = sys.stdin.readline

def dfs(v,visited, adj_list):
    visited[v] = True
    next_v = adj_list[v] 
    if not visited[next_v]: 
        dfs(next_v, visited, adj_list)

def unful_sutdents(n,A,B):
    # 인접 그래프 만들기 : list[원하는 수업] = 듣고싶은 수업
    adj_list = [0] * (n+1) 
    for i in range(1, n+1):
        adj_list[A[i]] = B[i]
        
    visited = [False] * (n+1)
    cycles = 0
    
    for i in range(1, n+1):
        if not visited[i]: # 학생 번호를 가져오고 교환되어있는지 체크
            dfs[i, visited, adj_list] 
            cycles += 1
            
    return n - cycles

# 입력 받기
n = int(input().strip())
A = [0] + list(map(int, input().strip().split()))
B = [0] + list(map(int, input().strip().split()))

# 결과 출력
print(unful_sutdents(n, A, B))