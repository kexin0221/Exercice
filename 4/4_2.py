import time
# print(time.strftime("%Y/%m/%d %H:%M:%S", time.localtime()))
# print(time.localtime())
# print(time.asctime())
# print(time.ctime())
# print(time.strftime("%Y/%m/%d %H:%M:%S", time.gmtime()))
# import locale
# locale.setlocale(locale.LC_CTYPE, 'chinese')
# print(time.strftime("%Y年%m月%d日%H小时%M分钟%S秒", time.localtime()))
# print('{}/{}/{} {}:{}:{}'.format(time.localtime().tm_year,
#         time.localtime().tm_mon,time.localtime().tm_mday,
#         time.localtime().tm_hour,time.localtime().tm_min,
#         time.localtime().tm_sec))
while True:
    print(time.strftime("%Y/%m/%d %H:%M:%S", time.localtime()))
    time.sleep(1)