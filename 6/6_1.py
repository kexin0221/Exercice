try:
    f = open("count.dat", "r+")
    num = f.readline().strip()
    try:
        num = int(num) if num else 0  # 处理空文件或空白内容
        num += 1
    except ValueError:  # 处理文件内容不是数字的情况
        num = 1
    print(f"You have opened the file for {num} times.")
    f.seek(0)
    f.write(str(num))
except FileNotFoundError as ex:
    f = open("count.dat", "w")
    f.write("1")
    print("Welcome! It's your first time to open the file.")
finally:
    f.close()
