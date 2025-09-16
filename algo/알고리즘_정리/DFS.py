def dfs(adj_list):
    # 방문한 노드를 추적하는 리스트 (False: 방문하지 않음, True: 방문함)
    visited = [False] * len(adj_list)
    graph_count = 0
    
    for i in range(len(visited)):  # 0부터 시작
        if not visited[i]:
            dfs_utils(adj_list, i, visited)
            graph_count += 1
    
    return graph_count

def dfs_utils(adj_list, visit_num, visited):
    # 현재 노드를 방문 처리
    visited[visit_num] = True
        
    # 현재 노드의 인접 노드들을 가져옴
    for node in adj_list[visit_num]:
        if not visited[node]:  # 방문하지 않은 노드만 탐색
            dfs_utils(adj_list, node, visited)
    
graph1 = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5, 6],
    3: [1],
    4: [1, 7],
    5: [2],
    6: [2],
    7: [4]
}

graph2 = {
    0: [1],
    1: [0],
    2: [3],
    3: [2]
}


adj_list1 = list(graph1.values())
print(dfs(adj_list1))  # 출력: 1

adj_list2 = list(graph2.values())
print(dfs(adj_list2))  # 출력: 2