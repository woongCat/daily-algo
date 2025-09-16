import sys

input = sys.stdin.readline

N, K = map(int,input().strip().split())

hint = input().strip()

for i in range(K):
    password = input().strip()
    res = "false"
    a = 0
    if len(password) > len(hint):
        for j in password:
            if j == hint[a]:
                a += 1
            if a == N:
                res = "true"
                break
    print(res)