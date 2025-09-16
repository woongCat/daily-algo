n,k = map(int,input().split())
arr = list(map(int,input().split(',')))

length = n
for _ in range(k):
    for i in range(1,length):
        arr[i-1] = arr[i] - arr[i-1]
    length -= 1
    
print(','.join(map(str,arr[:length])))