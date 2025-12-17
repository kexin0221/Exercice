votes = [['张三', 6], ['李四', 8], ['王二', 3], ['张三', 5], ['王二', 4], ['张三', 3]]
result = {}
count = {}
for name, score in votes:
    if name in result:
        result[name] += score
        count[name] += 1
    else:
        result[name] = score
        count[name] = 1

for name in result:
    result[name] = round(result[name] / count[name], 2)

print(result)