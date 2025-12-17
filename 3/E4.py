str = input('please input a string:').lower()
list = [0 for i in range(0, 26)]
for i in range(len(str)):
    list[ord(str[i]) - 97] = list[ord(str[i]) - 97] + 1
print(list)