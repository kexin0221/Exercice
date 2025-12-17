str = 'nanjing'
stack = []
for i in range(len(str)):
    stack.append(str[i])
reverse_str = ''
for i in range(len(stack)):
    reverse_str += stack.pop()
print(reverse_str)
