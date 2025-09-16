import heapq
import sys

input = sys.stdin.readline

abs_heap = []
n = int(input())

for _ in range(n):
    x = int(input())
    if x != 0:
        heapq.heappush(abs_heap, (abs(x),x))
    else:
        if abs_heap:
            print(heapq.heappop(abs_heap)[1])
        else:
            print(0)
