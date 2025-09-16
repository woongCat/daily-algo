arr = input()

length = len(arr)
dim_list = [[1,length]]
for i in range(length//2-1,0,-1):
    if length % i == 0:
        if i <= length//i:
            dim_list.append([i,length//i])
            break

R = dim_list[-1][0]     
C = dim_list[-1][1]
res = []

for i in range(R):
    for j in range(i,length,R):
        res.append(arr[j])

        
print(''.join(res))