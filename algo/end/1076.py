answer_dict = {"black" : 0,"brown":1,"red":2, "orange":3, "yellow":4, "green" : 5 , "blue":6, "violet":7, "grey":8, "white":9}
time_dict = {"black" : 1,"brown":10, "red":100, "orange":1000, "yellow":10000, "green" : 100000, "blue":1000000, "violet":10000000, "grey":100000000, "white":1000000000}

answer_1 = input().strip()
answer_2 = input().strip()
time_1 = input().strip()

print((answer_dict[answer_1]*10 + answer_dict[answer_2]) * time_dict[time_1])