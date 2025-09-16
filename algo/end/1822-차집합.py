import sys

input = sys.stdin.readline

def main():
    a,b = map(int,input().split())
    arr1 = set(map(int,input().split()))
    arr2 = set(map(int,input().split()))
    lst = arr1-arr2
    if lst:
        print(len(lst))
        print(*sorted(lst))
    else:
        print(0)
        
if __name__ == "__main__":
    main()
    