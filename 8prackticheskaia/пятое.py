n = int(input("введите число"))

a = 0
b = 0

for i in range(n):
    j = int(input())

    if j > a:
        b = a
        a = j

    elif j > b:
        b = j

print("максимальное :", a)
print("второе по величине :" , b)