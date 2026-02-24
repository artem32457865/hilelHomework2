txt = input("Введи своє ім'я: ")
txt_game = input("Введи свою улюблену гру: ")

if "python" in txt_game:
    print(f"Привіт {txt}! Твоя улюблена гра {txt_game}. (в реченні є слово пайтон)")
else:
    print(f"Привіт {txt}! Твоя улюблена гра {txt_game}.")