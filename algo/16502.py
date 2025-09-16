import sys

input = sys.stdin.readline

a = int(input())
b = int(input())

adj_lst = [[] for _ in range(4)]

for _ in range(b):
    node_1, node_2, possibilty = input().strip().split()