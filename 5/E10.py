from pypinyin import pinyin

students = [{'ID': '01', 'name': '黎明', 'gender': '男', 'age': 16, 'height': 1.88},
            {'ID': '02', 'name': '赵怡春', 'gender': '女', 'age': 20, 'height': 1.78},
            {'ID': '03', 'name': '张富平', 'gender': '男', 'age': 18, 'height': 1.81},
            {'ID': '04', 'name': '白丽', 'gender': '女', 'age': 18, 'height': 1.86},
            {'ID': '05', 'name': '牛玉德', 'gender': '男', 'age': 17, 'height': 1.74},
            {'ID': '06', 'name': '姚华', 'gender': '女', 'age': 18, 'height': 1.75},
            {'ID': '07', 'name': '李南', 'gender': '男', 'age': 16, 'height': 1.76}]
print('by ID:')
sorted_ID = sorted(students, key=lambda x: x['ID'])
for student in sorted_ID:
    print(student.get('name'), end=' ')
print('\nby name:')
sorted_name = sorted(students, key=lambda x: ''.join(p[0] for p in pinyin(x['name'], heteronym=True)[0]))
for student in sorted_name:
    print(student.get('name'), end=' ')
print('\nby gender:')
sorted_gender = sorted(students, key=lambda x: ''.join(p[0] for p in pinyin(x['gender'], heteronym=True)[0]))
for student in sorted_gender:
    print(student.get('name'), end=' ')
print('\nby age:')
sorted_age = sorted(students, key=lambda x: x['age'])
for student in sorted_age:
    print(student.get('name'), end=' ')
print('\nby height:')
sorted_height = sorted(students, key=lambda x: x['height'])
for student in sorted_height:
    print(student.get('name'), end=' ')
