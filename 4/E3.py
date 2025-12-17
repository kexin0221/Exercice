import time
import re
strtime = input()
year, month, day = re.split('/', strtime)
timeTuple = (int(year), int(month), int(day), 0, 0, 0, 0, 0, 0) # 一周的第几日，一年的第几日，夏令时
myTime = time.mktime(timeTuple)
print(time.localtime(myTime).tm_wday + 1)