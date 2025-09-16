n = int(input())
string = input().strip()

bigdata_num = string.count("bigdata")
security_num = string.count("security")

if bigdata_num > security_num:
    print("bigdata?")
elif bigdata_num < security_num:
    print("security!")
else:
    print("bigdata? security!")