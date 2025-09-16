from collections import defaultdict

tickets = [["ICN", "JFK"], ["HND", "IAD"], ["JFK", "HND"]]
# 그래프 생성
graph = defaultdict(list)
for s,e in tickets:
    graph[s].append(e)

for start,end in tickets:
    graph[start].append(end)
# 순서가 A~Z 순서로 가야하고 stack을 이용할거니 거꾸로 정렬
for key in graph.keys():
    graph[key].sort(reverse=True)

answer = []
path = ['ICN']
# dfs 알고리즘 만들기
while path:
    now = path[-1]
    if now not in graph or len(graph[now]) == 0:
        answer.append(path.pop())
    else:
        path.append(graph[now].pop())

print(answer)