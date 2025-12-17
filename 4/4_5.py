import jieba
import wordcloud
import matplotlib.pyplot as plt
strs = '南京市长江大桥欢迎您'
# print(jieba.__lcut_all(strs))
words = jieba.__lcut(strs)
words = ' '.join(words)
img = plt.imread('heart.png')
wc = wordcloud.WordCloud(background_color='white', font_path="msyh.ttc", mask=img)
wc.generate(words)
wc.to_file("img2.png")

