# 동적 프로그래밍으로 피보나치를 구현하면 됨
# 문제가 리컬시브를 요구하고 있으니 리컬시브 리미트를 10의 8승 정도로 하면 될듯
# 그러므로 1번 코드와 2번 코드 둘 다 동적 프로그래밍으로 구현해보자

# 근데 구현은 성공했는데 둘다 이 코드로는 python에서 메모리초과가 난다.


import sys

sys.setrecursionlimit(10 ** 8)

# 1번째 코드 구현
def fib(n, memo={}):
    mod = 1000000007
    if n == 1 or n == 2:
        return 1
    if n not in memo:
        memo[n] = (fib(n-1) + fib(n-2))%mod
    return memo[n]

# 2번째 코드 구현 # 리스트를 사용하면 메모리가 초과할듯
def fibonacci(n):
    mod = 1000000007
    f = [0,1,1]
    for i in range(3,n+1):
        f.append((f[i-1] + f[i-2])%mod)
    return f[n]

if __name__ == "__main__":
    n = int(input())
    print(fib(n), n-2)
    # print(fibonacci(n), n-2)
    
#######
# 세상에 이런 코드가 존재한다.

def matrix_mult(A, B, mod):
    return [[(A[0][0]*B[0][0] + A[0][1]*B[1][0]) % mod,
             (A[0][0]*B[0][1] + A[0][1]*B[1][1]) % mod],
            [(A[1][0]*B[0][0] + A[1][1]*B[1][0]) % mod,
             (A[1][0]*B[0][1] + A[1][1]*B[1][1]) % mod]]

def matrix_exponentiation(matrix, power, mod):
    result = [[1, 0], [0, 1]]  # Identity matrix
    while power:
        if power % 2:
            result = matrix_mult(result, matrix, mod)
        matrix = matrix_mult(matrix, matrix, mod)
        power //= 2
    return result

def fib(n):
    mod = 1000000007
    if n == 1 or n == 2:
        return 1
    base_matrix = [[1, 1], [1, 0]]
    result_matrix = matrix_exponentiation(base_matrix, n - 1, mod)
    return result_matrix[0][0]

if __name__ == "__main__":
    n = int(input())
    print(fib(n))