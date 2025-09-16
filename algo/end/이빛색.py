# 빨간색: 620nm 이상 780nm 이하
# 주황색: 590nm 이상 620nm 미만
# 노란색: 570nm 이상 590nm 미만
# 초록색: 495nm 이상 570nm 미만
# 파란색: 450nm 이상 495nm 미만
# 남색: 425nm 이상 450nm 미만
# 보라색: 380nm 이상 425nm 미만

nm = int(input())

if 620 <= nm:
    print("Red")
elif 590 <= nm:
    print("Orange")
elif 570 <= nm:
    print("Yellow")
elif 495 <= nm:
    print("Green")
elif 450 <= nm:
    print("Blue")
elif 425 <= nm:
    print("Indigo")
else:
    print("Violet")