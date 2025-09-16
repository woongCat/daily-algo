import sys

input = sys.stdin.readline

def vowel_check(s):
    vowel_num = 0 # 모음이 0개인지 확인하기 위한 변수
    vowel_count = 0 # 모음이 연속으로 몇개 나오는지 체크하기 위한 변수
    not_vowel_count = 0 # 자음이 연속으로 몇개 나오는지 체크하기 위한 변수
    if s[0] in vowel:
        vowel_count += 1
        vowel_num += 1
    else:
        not_vowel_count += 1
    for i in range(1,len(s)):
        if s[i-1] == s[i]: # 2연속 같은 알파벳 체크
            if s[i-1] + s[i] == "ee" or s[i-1] + s[i] == "oo":
                pass
            else:
                return False
        if s[i] in vowel: # 3연속 모음 체크
            vowel_count += 1
            vowel_num += 1
            not_vowel_count = 0
        else : # 3연속 자음 체크
            not_vowel_count += 1
            vowel_count = 0
        if vowel_count == 3 or not_vowel_count == 3:
            return False
    if vowel_num == 0:
        return False
    return True

if __name__ == "__main__":
    
    vowel = ['a','e','i','o','u']
    
    while True:
        s = input().strip()
        if s == 'end':
            break
        res = vowel_check(s)
        if res:
            print(f'<{s}> is acceptable.')
        else:
            print(f'<{s}> is not acceptable.')