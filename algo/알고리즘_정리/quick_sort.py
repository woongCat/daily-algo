import sys

sys.setrecursionlimit(100000)

# 1. 피벗설정
# 2. 분할
# 3. 재귀
# 4. 결합

def partition(arr, p, r):
    global c
    global b
    x = arr[r]
    i = p - 1 # 피벗보다 작은 구역 # 여기가 핵심이었음 -1이라고 리스트밖이라고 생각할 필요가 없었음
    for j in range(p,r):
        if arr[j] <= x:
            i += 1 # 왜냐하면 여기서 항상 +1을 해주니까 # 근데 이걸 왜 해주지?
            arr[i], arr[j] = arr[j], arr[i]
            c += 1
            if b == c:
                print(arr[i], arr[j])
                exit()
    if i + 1 != r:
        arr[i+1], arr[r] = arr[r], arr[i+1]
        c += 1
        if b == c:
            print(arr[i+1],arr[r])
            exit()
    return i + 1
        
    
def quick_sort(arr,p,r):
    if p < r:
        q = partition(arr,p,r)
        quick_sort(arr, p, q-1) # 왼쪽 부분 배열
        quick_sort(arr, q+1, r) # 우측 부분 재배열
        
        
if __name__ == "__main__":
    a,b = map(int,input().split())
    arr = list(map(int,input().split()))
    p = 0 # 처음 값
    r = len(arr)-1 # 끝단 설정
    c = 0 # 카운트 값
    quick_sort(arr,p,r)
    print(-1)
