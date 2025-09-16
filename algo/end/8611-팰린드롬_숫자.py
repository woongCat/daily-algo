# 1. 숫자를 받아서 이진법으로 바꿔줌
# 2. 뒤집은 숫자와 원래가 같은 숫자인지 확인함
# 예상 되는 오류) 10**100은 너무 큰 숫자라서 python에서 시간초과가 안날지 모르겠음

import sys

input = sys.stdin.readline

def is_palindrome(s):
    return s == s[::-1]

def convert_to_base(num, base):
    """10진수를 base 진법으로 변환"""
    digits = []
    while num:
        digits.append(str(num % base))  # 나머지를 저장
        num //= base
    return ''.join(digits[::-1])  # 역순으로 정렬하여 반환

n = int(input().strip())
selected = False
for i in range(2,11):
    try:
        trans_n = convert_to_base(n,i)
        if is_palindrome(trans_n):
            print(i, trans_n)
            selected = True
    except ValueError:
        pass

if not selected:
    print("NIE")
