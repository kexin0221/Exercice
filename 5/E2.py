strs = "Nanjing University of Finance and Economics, School of Information Engineering"
words = strs.split()
new_words = []
for word in words:
    count = 0
    for i in range(len(word)):
        if word[i] == 'n' or word[i] == 'N':
            count += 1
    if count >= 2:
        new_words.append(word)
new_words.sort()
new_str = ' '.join(new_words)
print(new_str)
