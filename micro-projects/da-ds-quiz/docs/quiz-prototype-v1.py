# === ШАГ 1: Структура данных (Модель задачи) ===
# Создаем список, где каждая задача — это словарь с кодом, вариантами и правильным ответом.
questions = [
    {
        "id": 1,
        # Переводим словесную задачу в код на Python
        "code": (            
            "goods_count = 10\n"
            "avg_price = 21\n"
            "total_price = goods_count * avg_price\n"
            "\n"            
            "total_price += 2 * 45\n"
            "goods_count += 2\n"
            "\n"
            "new_avg_price = total_price / goods_count\n"
            "print(new_avg_price)"
        ),
        "options": {
            "А": "23.0",
            "Б": "25.0",
            "В": "24.5",
            "Г": "22.5"
        },
        "correct_answer": "Б"  # (10*21 + 2*45) / 12 = (210 + 90) / 12 = 300 / 12 = 25.0
    }
]

# === ШАГ 2: Вывод задачи и получение ответа ===
# Берем первую задачу из списка
current_question = questions[0]

print("--- ЗАДАНИЕ 1 ---")
print("Что выведет следующий код на Python?\n")

# Оформляем блок кода, чтобы он выделялся в консоли
print("┌" + "─" * 42)
for line in current_question["code"].split("\n"):
    print(f"│ {line}")
print("└" + "─" * 42)
print()

# Выводим варианты ответов
print("Варианты ответа:")
for letter, text in current_question["options"].items():
    print(f"  {letter}) {text}")
print()

# Получаем ответ от пользователя и приводим его к верхнему регистру (чтобы 'б' и 'Б' работали одинаково)
user_answer = input("Ваш ответ (А, Б, В, Г): ").strip().upper()

# Проверяем ответ
if user_answer == current_question["correct_answer"]:
    print("\n🎉 Правильно! Отличная работа.")
else:
    print(f"\n❌ Неправильно. Правильный ответ: {current_question['correct_answer']}")
