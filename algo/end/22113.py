import sys

input = sys.stdin.readline

N,M = map(int,input().split())
bus_numbers = list(map(int, input().strip().split()))
bus_paires = [list(map(int, input().strip().split())) for _ in range(N)]
total_pair = 0
for i in range(M-1):
    total_pair += bus_paires[bus_numbers[i]-1][bus_numbers[i+1]-1]
    
print(total_pair)