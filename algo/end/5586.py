string = input()
joi_cnt = 0
ioi_cnt = 0

for i in range(len(string)):
    a = string[i:i+3]
    if a == "JOI":
        joi_cnt += 1
    elif a == "IOI":
        ioi_cnt += 1
print(joi_cnt)
print(ioi_cnt)