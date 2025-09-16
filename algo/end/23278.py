import sys

input = sys.stdin.readline

N,L,H = map(int,input().split())
arr = sorted(map(int,input().split()))

print(sum(arr[L:-H])/(N-L-H))