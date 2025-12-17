num = int(input('please input a number:'))

def convert(num, a):
    if num == 0:
        return "0"
    digits = "0123456789ABCDEF"
    if num < a:
        return digits[num]
    else:
        return convert(num // a, a) + digits[num % a]
print(convert(num, 2))