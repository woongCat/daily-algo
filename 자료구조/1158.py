# 메모리를 무식하게 많이 쓰는 방법 1

n, k = map(int,input().split())

누가_죽을래 = [str(i) for i in range(1,n+1)]
count = 0
first_index = 0
result = []

while len(result) < n:
    count += 1
    if count == k:
        result.append(누가_죽을래[first_index])
        first_index += 1
        count = 0
    else:
        누가_죽을래.append(누가_죽을래[first_index])
        first_index += 1
    
print("<"+", ".join(result)+">")