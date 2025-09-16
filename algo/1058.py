import sys
input = sys.stdin.readline

n = int(input())
adj_lst = [[] for _ in range(n)]

for i in range(n):
    bool_friend = input().strip()
    for j in range(n):
        if bool_friend[j] == "Y":
            adj_lst[i].append(j)
            
print(adj_lst)