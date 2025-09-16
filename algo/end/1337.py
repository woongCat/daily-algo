import sys

input = sys.stdin.readline

def check_serial(arr_slide, serial):
    count = 0
    for i in arr_slide: # 원래 배열
        if i in serial: # 만든 배열
            count += 1
    return count

def get_serial(n,arr):
    max_count = 0
    for i in range(n):
        serial = [j for j in range(arr[i],arr[i]+5)] # 만든 배열
        arr_slide = arr[i:i+5] # 원래 배열
        max_count = max(max_count,check_serial(arr_slide, serial))
        if max_count == 5:
            break
    return max_count
        

if __name__ == "__main__":
    n = int(input())

    arr = [int(input()) for _ in range(n)]
    arr.sort()
    
    print(5-get_serial(n,arr))
    
