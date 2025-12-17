# scores = [87, 45, 79, 91, 56, 77, 84]
# # for score in scores:
# #     if score > 60:
# #         print(score)
# print([score for score in scores if score > 60])
# scores = {'01': 87, '02': 45, '03': 79, '04': 91, '05': 56, '06': 77, '07': 84}
# for num, score in scores.items():
#     if score > 60:
#         print(num, end=' ')
# for key in scores:
#     if scores.get(key) > 60:
#         print(key, end=' ')

numbers = ['01', '02', '03', '04', '05', '06', '07']
scores = [87, 45, 79, 91, 56, 77, 84]
score_dict = dict(zip(numbers, scores))
for num in score_dict:
    if score_dict[num] >= 60:
        print(num, end=' ')
