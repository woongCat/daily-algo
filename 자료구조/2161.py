n = int(input())
lst = [i for i in range(1,n+1)]
result = []
point = 0

for i in range(2*n-1):
    if point%2 == 1:
        lst.append(lst[point])
        point +=1
    elif point%2 == 0:
        result.append(lst[point])
        point +=1
    
print(*result)