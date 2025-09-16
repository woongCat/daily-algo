num_1,num_2 = input().split()
num_1,num_2 = list(num_1), list(num_2)

five_to_six = lambda x : '5' if x == '6' else x
six_to_five = lambda x : '6' if x == '5' else x

min_num_1 = int(''.join(list(map(six_to_five,num_1))))
min_num_2 = int(''.join(list(map(six_to_five,num_2))))
max_num_1 = int(''.join(list(map(five_to_six,num_1))))
max_num_2 = int(''.join(list(map(five_to_six,num_2))))

print(max_num_1 + max_num_2, min_num_1+min_num_2)