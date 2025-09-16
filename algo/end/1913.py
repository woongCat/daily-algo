from collections import deque

# n = 7, k= 35
# 49 26 27 28 29 30 31
# 48 25 10 11 12 13 32
# 47 24 9  2  3  14 33 
# 46 23 8  1  4  15 34
# 45 22 7  6  5  16 35
# 44 21 20 19 18 17 36
# 43 42 41 40 39 38 37
# 5 7

# 붙여가는 식으로 만들면 되겠다.
def add_square(n,square):
    for i in range(3,n+1,2):
        if len(square) != i:
            first_row = [i**2] + [j for j in range((i-2)**2+1,(i-2)**2+(i-2)+2)]
            square.appendleft(deque(first_row))
            last_row = [j for j in range(i**2-(i-1),i**2-(i-1)*2-1,-1)]
            square.append(deque(last_row))
            left_row = [j for j in range(i**2, i**2-(i-1), -1)]
            right_row = [j for j in range(i**2-(i-1)*3,i**2-(i-1)*2)]
            for j in range(1,i-1):
                square[j].appendleft(left_row[j])
                square[j].append(right_row[j])
    return square

def find_number_in_square(square,k):
    for i in range(len(square)):
        print(*square[i])
        for j in range(len(square[i])):
            if square[i][j] == k:
                pos = (i+1,j+1)
    print(*pos)
    return

if __name__ == "__main__":
    n = int(input())
    k = int(input())

    lst = [i for i in range(n**2,0,-1)]

    basic_square = deque([
        deque([9, 2, 3]),
        deque([8, 1, 4]),
        deque([7, 6, 5])
    ])

    square =add_square(n,basic_square)
    find_number_in_square(square,k)