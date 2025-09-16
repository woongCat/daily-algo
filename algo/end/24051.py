import sys
input = sys.stdin.readline

n,k = map(int,input().split())
arr = list(map(int,input().split()))


def insert_sort(n,k,arr):
    c = 0
    for i in range(1,n):
        loc = i - 1
        new_item = arr[i]
        while 0 <= loc and new_item < arr[loc]:
            arr[loc + 1] = arr[loc] 
            loc -= 1
            c += 1
            if c == k:
                return arr[loc+1]
        if loc + 1 != i:
            arr[loc + 1] = new_item 
            c += 1 
            if c == k:   
                return arr[loc+1]
    return -1       
print(insert_sort(n,k,arr))
