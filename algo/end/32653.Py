import sys

input = sys.stdin.readline

def gcd(a,b):
    while b != 0:
        r = a%b
        a = b
        b = r
    return a

def lcm(a,b):
    return a*b/gcd(a,b)

def check_even(arr,res):
    i = 1
    while True:
        for stake in arr:
            if stake//(res*i) == 2:
                continue
            else:
                i += 1
                break
        return int(res*i)

if __name__ == "__main__":
    n = int(input())
    stake_size = list(map(int,input().strip().split()))
    res = stake_size[0]
    
    for i in range(1,n):
        res = lcm(res,stake_size[i])
    
    print(check_even(stake_size,res))
        