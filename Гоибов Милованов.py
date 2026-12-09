import random
number = random.randint(1, 100)
attempts = 0
print("Я загадал число от 1 до 100.Угадай.")
while True:
    guess = int(input("Введи свое число:"))
    attempts +=1
    if guess < number:
        print("Твое число меньше загаданного")
    elif guess > number:
        print("Твое число больше загаданного")
    else:
        print(f"Верное число")