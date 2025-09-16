import sys

input = sys.stdin.readline

T = int(input())

def bin_sum(a,b):
    a,b = int(a,2), int(b,2)
    return bin(a+b)

# def bin_sum(a,b):
#     while b != 0:
#         carry = a & b
#         a = a^b
#         b = carry<<1
#         return a

if __name__ == '__main__':
    for _ in range(T):
        a,b = input().split()
        print(bin_sum(a,b)[2:])