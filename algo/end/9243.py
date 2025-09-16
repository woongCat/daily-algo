import sys

input = sys.stdin.readline

n = int(input())

def reverse_binary(file):
    return ''.join(['1' if bit == '0' else '0' for bit in file])

file = input().strip()
reverse_file = reverse_binary(file)
delete = input().strip()

if n % 2 == 0:
    if file == delete:
        print("Deletion succeeded")
    else:
        print("Deletion failed")
else:
    if reverse_file == delete:
        print("Deletion succeeded")
    else:
        print("Deletion failed")
    