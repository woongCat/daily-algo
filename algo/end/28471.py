import sys

input = sys.stdin.readline

def sort_score():
    arr = list(map(int,input().split()))
    trick_arr = sorted(arr[2:], reverse=True)
    return max(arr[0],arr[1]) + trick_arr[0] + trick_arr[1]

if __name__ == "__main__":
    N = int(input())
    max_score = 0
    for _ in range(N):
        max_score = max(max_score, sort_score())
    print(max_score)
