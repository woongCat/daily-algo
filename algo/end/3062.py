n = int(input().strip())

for _ in range(n):
    number = input().strip()
    reverse_number = number[::-1]
    res = str(int(number) + int(reverse_number))
    if res == res[::-1]:
        print("YES")
    else:
        print("NO")