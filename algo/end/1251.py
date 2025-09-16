# 브루트 포스인거 같다.

string = input()
length = len(string)
lst = []

for i in range(1,length):
    for j in range(i,length):
        a = string[:i][::-1]
        b = string[i:j][::-1]
        c = string[j:][::-1]
        # 1보다 크다는 조건을 추가해줘야 한다.
        if len(a) >=1 and len(b) >= 1 and len(c) >= 1:
            lst.append(a+b+c)
lst.sort()
print(lst[0])    