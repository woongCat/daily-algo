n = list(map(int,list(input())))

yes = False
if len(n) == 1:
    print("NO")
else:
    for i in range(len(n)):
        left_product = 1
        right_product = 1
        for j in range(i):
            left_product *= n[j]
        for j in range(i,len(n)):
            right_product *= n[j]
        if left_product == right_product:
            print("YES")
            yes = True
            break

    if not yes:
        print("NO")