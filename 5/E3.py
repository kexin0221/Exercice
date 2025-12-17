votes = [['张三', 6], ['李四', 8], ['王二', 3], ['张三', 5], ['王二', 4], ['张三', 3]]
result = {}
for name, score in votes:
    if name in result:
        result[name] += score
    else:
        result[name] = score
print(result)