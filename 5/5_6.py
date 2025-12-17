# import operator
# cities = [('Nanjing', 2), ('Shanghai', 6), ('Hangzhou', 4)]
# print(sorted(cities, key=operator.itemgetter(0)))
# print(sorted(cities, key=operator.itemgetter(1)))
# print(sorted(cities, key=lambda a: (a[0], a[1])))
cities = {'Nanjing': 2, 'Shanghai': 6, 'Hangzhou': 4}
print(sorted(cities.items(), key=lambda a: a[1]))