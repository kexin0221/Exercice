text = 'to be or not to be'
# words = text.lower().split()
# set = set(words)
# dict = {}
# for word in set:
#     # dict[word] = dict.get(word, 0) + 1
#     dict.update({word: words.count(word)})
# print(dict)

from collections import Counter
words = Counter(text)
print(words)