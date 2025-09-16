n = int(input())
numbers = list(map(int,input().split()))

even_numbers = [x for x in numbers if x % 2 == 0]
odd_numbers = [x for x in numbers if x % 2 == 1]
odd_numbers.sort(reverse=True)

if odd_numbers :
    if len(odd_numbers) % 2 == 0:
        print(sum(even_numbers) + sum(odd_numbers))
    else:
        odd_numbers.pop()
        print(sum(even_numbers) + sum(odd_numbers))
else:
    print(sum(even_numbers))