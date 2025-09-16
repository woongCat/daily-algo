import sys

input = sys.stdin.readline

n = int(input())
print('\n'.join(map(str,sorted([int(input()) for _ in range(n)], reverse=True))))
