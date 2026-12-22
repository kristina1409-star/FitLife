# Константы для расчёта количества воды
WATER_PER_KG = 30
WATER_L = 1000

print("Добро пожаловать в Fitlife!")

user_name = input("Введите свое имя:")
user_name = user_name.title()

print(f"Привет, {user_name}!")

user_age = int(input("Введите свой возраст (полных лет): "))

user_weight = float(
    input("Введите свой вес в килограммах: ").replace(",", "."))

user_height = float(
    input("Введи свой рост (в метрах, например 1.70:").replace(",", "."))

# Рассчёт индекса массы тела
bmi = user_weight / (user_height ** 2)
bmi_user = round(bmi, 1)

# Расчёт рекомендуемого количества воды в день
water_ml = user_weight * WATER_PER_KG
water_l = water_ml / WATER_L

print(f"Отчёт для пользователя: {user_name} ({user_age} г.)")
print(f"Твой индекс массы тела: {bmi_user}")
print(f"Рекомендуемая норма воды в день: {water_l:.1f} л. в день")
print("Расчёт окончен. Будьте здоровы!")
