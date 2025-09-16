a,b = map(int,input().split())

a -= 1
b -= 1

a_row,a_col = a//4, a%4
b_row,b_col = b//4, b%4
    
distance = abs(a_row - b_row) + abs(a_col - b_col)
print(distance)
