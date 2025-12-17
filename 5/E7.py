scores = {'01': 87, '02': 45, '03': 79, '04': 91, '05': 56, '06': 77, '07': 84}
print("please input a key:")

while True:
    key = input()
    if key in scores.keys():
        print("EXIST")
        break
    else:
        print("NOT EXIST")