day = 24
minutes = 60
current_time = day * minutes // 5
remaining_time = day * minutes - current_time
print("Сейчас:", current_time // minutes, "часа",current_time % minutes, "Минут")
print("До конца суток", remaining_time // minutes, "часов", remaining_time % minutes, "Минут.")