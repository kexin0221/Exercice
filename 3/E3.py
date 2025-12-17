import random

print("WELCOME TO GUESSING!!")
while True:
    print("Do you want to play?(0/1)")
    choose = int(input())
    if choose == 0:
        print("bye...")
        break
    else:
        ans = random.randint(1, 100)
        print("Please guess:")
        count = 0
        while True:
            num = int(input())
            count = count + 1
            if num > ans:
                print("too big!")
            elif num < ans:
                print("too small!")
            else:
                print("Congratulations!!!You're right!")
                print(f"You've guessed {count} times.")
                break
