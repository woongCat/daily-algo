print("n e")
print("- -----------")
res = 2.5
factorial = 2
print("0 1")
print("1 2")
print("2 2.5")
for i in range(3,10):
    factorial *= i
    res += (1/factorial)
    print(f"{i} {format(round(res,9), ".9f")}")
    
