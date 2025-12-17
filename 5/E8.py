str = 'to be or not to be'

words = str.lower().split()
dict = {}
for word in words:
    if word in dict:
        dict[word] += 1
    else:
        dict[word] = 1
sorted(dict, reverse=True)
print(dict)

