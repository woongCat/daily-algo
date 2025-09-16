T = int(input())

for _ in range(T):
    n = int(input())
    arr = [False] + [True for _ in range(n)]
    for i in range(2,n+1):
        for j in range(i,n+1,i):
            if arr[j] == True:
                arr[j] = False
            else:
                arr[j] = True
        print(arr)
    print(sum(arr))
        