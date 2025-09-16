import sys

input = sys.stdin.readline
facto_list = [1,2,6,24,120]

while True:
    arr = list(map(int,list(input().strip())))
    if arr[0] == 0:
        break
    res = 0
    length = len(arr)
    facto = facto_list[:length][::-1]
    for i in range(length):
        res += arr[i] * facto[i]
    print(res)
        
    