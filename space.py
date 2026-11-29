import time

def draw_color_portal():
    print("\n" * 2) 
    
    # Цветовые коды
    RED = '\033[91m'      # Ярко-красный
    YELLOW = '\033[93m'   # Ярко-желтый
    BLUE = '\033[94m'     # Ярко-синий
    PURPLE = '\033[95m'   # Пурпурный (фиолетовый)
    RESET = '\033[0m'     # Сброс цвета (обязательно в конце!)

    for y in range(15):
        for x in range(35):
            dist = ((x - 17)**2 + (y - 7)**2) ** 0.5
            
            if dist < 2.5:
                # Ядро портала - Красный
                print(f"{RED} @ {RESET}", end="") 
            elif dist < 5:
                # Сияние - Желтое
                print(f"{YELLOW} * {RESET}", end="")
            elif dist < 7.5:
                # Лучи - Синие
                print(f"{BLUE} + {RESET}", end="")
            elif dist < 10:
                # Пыль - Пурпурная
                print(f"{PURPLE} . {RESET}", end="")
            else:
                # Космос - просто пустота
                print("   ", end="")
                
        print() 

    print("\n" * 2)

# Запускаем
draw_color_portal()

print("Портал открыт. Добро пожаловать в неизведанное... 🌌")
print()
