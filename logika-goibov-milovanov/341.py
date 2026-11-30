n = int(input())
a = n - n // 2 - n // 3 - n // 5
a = a + n // 6 + n // 10 + n // 15 - n // 30
print(a)