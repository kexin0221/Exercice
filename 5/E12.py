strs = 'to be or not to be'
words = strs.split()
sorted_words = sorted(words, reverse=True)
sorted_str = ''
for word in sorted_words:
    sorted_str += word + ' '
print(sorted_str)