def select_sort(n, arr, res):
    for last in range(n-1, -1, -1):
        
        # 정렬 과정 중 목표 배열과 동일한지 확인
        if arr == res:
            return 1
        
        # 현재 범위에서 최대값과 인덱스를 찾기
        max_idx = 0
        for j in range(1, last + 1):
            if arr[j] > arr[max_idx]:
                max_idx = j
                
        # 최대값을 마지막 위치로 이동
        if max_idx != last:
            arr[last], arr[max_idx] = arr[max_idx], arr[last]
            

    return 0
    
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int,input().split()))
    res = list(map(int,input().split()))

    print(select_sort(n, arr,res))