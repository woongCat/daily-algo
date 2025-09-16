problem_solved = 0
solved_time = 0
penalty_check = dict()

while True:
    arr = input().split()
    if arr[0] == '-1':
        break
    if arr[2] == 'right':
        problem_solved += 1
        solved_time += int(arr[0])
        if penalty_check.get(arr[1]):
            solved_time += penalty_check[arr[1]]
    if arr[2] == 'wrong':
        if penalty_check.get(arr[1]):
            penalty_check[arr[1]] += 20
        else:
            penalty_check[arr[1]] = 20
            
print(problem_solved, solved_time)