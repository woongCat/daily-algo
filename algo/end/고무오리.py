a = input()
problems = 0
while True:
    a = input()
    if a == "고무오리 디버깅 끝":
        if not problems:
            print("고무오리야 사랑해")
        else:
            print("힝구")
        break
    if a == "고무오리":
        if problems == 0:
            problems += 2
        else:
            problems -=1
    else:
        problems += 1
    
    