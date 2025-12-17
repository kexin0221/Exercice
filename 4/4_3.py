import time
import re
strtime = input()
year, month, day, hour, minute, second = re.split('[/: ]', strtime)
timeTuple = (int(year), int(month), int(day), int(hour), int(minute),
             int(second), 0, 0, 0) # 一周的第几日，一年的第几日，夏令时
myTime = time.mktime(timeTuple)
print(time.localtime(myTime))
print(time.time())
print(time.strptime('2025/02/21 11:11:11', '%Y/%m/%d %H:%M:%S'))
