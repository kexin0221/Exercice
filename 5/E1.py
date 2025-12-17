print("please input the string:")
strs = []
while True:
    word = input().lower()
    if word == "":
        break
    strs.append(word)
dict = {}
for word in strs:
    if word[-1] not in dict:
        dict[word[-1]] = []
    dict[word[-1]].append(word)
print(dict)
