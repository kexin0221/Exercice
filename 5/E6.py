scores = {'01': 87, '02': 45, '03': 79, '04': 91, '05': 56, '06': 77, '07': 84}
for key in scores.keys():
    if scores.get(key) >= 60:
        print(key)