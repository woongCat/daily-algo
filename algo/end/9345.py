import sys

input = sys.stdin.readline

def cal_money():
    s = int(input())
    n = int(input())
    for _ in range(n):
        p,q = map(int,input().split())
        s += p*q
    print(s)

if __name__ == "__main__":
    T = int(input())
    for _ in range(T):
        cal_money()