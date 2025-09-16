n = input().strip()
f = int(input())

def two_set(num):
    num = str(num)
    if len(num) < 2:
        num = '0' + num
    return num

front_n = n[:-2]
behind_n = n[-2:]

for i in range(100):
    num = front_n + two_set(i)
    num = int(num)
    res = i
    if num%f == 0:
        break

print(two_set(res))
