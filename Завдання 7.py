# Завдання 7.
# Написати програму, яка імітує велику кількість кидків кубиків, обчислює суми чисел, 
# які випадають на кубиках, і визначає ймовірність кожної можливої суми.
# Створити симуляцію, де два кубики кидаються велику кількість разів. 
# Для кожного кидка визначте суму чисел, які випали на обох кубиках. 
# Підрахувати, скільки разів кожна можлива сума (від 2 до 12) з’являється у процесі 
# симуляції. Використовуючи ці дані, обчисліть імовірність кожної суми.
# На основі проведених імітацій створіть таблицю або графік, який відображає 
# ймовірності кожної суми, виявлені за допомогою методу Монте-Карло.

import random
import matplotlib.pyplot as plt
import pandas as pd
# Функція моделює кидання двох кубиків
def monte_carlo_dice_simulation(num_trials=500000):
    # Створюємо словник для підрахунку сум (2–12)
    sums_count = {i: 0 for i in range(2, 13)}
    # Виконуємо багато кидків
    for _ in range(num_trials):
        # Кидаємо два кубики
        s = random.randint(1, 6) + random.randint(1, 6)
        sums_count[s] += 1  # Збільшуємо лічильник відповідної суми
    # Обчислюємо ймовірності
    probabilities = {s: c / num_trials for s, c in sums_count.items()}
    return sums_count, probabilities

# Аналітичні ймовірності
def analytical_probabilities():
    # Кількість способів отримати кожну суму
    ways = {
        2: 1,  3: 2,  4: 3,  5: 4,  6: 5,
        7: 6,  8: 5,  9: 4, 10: 3, 11: 2, 12: 1
    }
    # Загальна кількість можливих результатів (6×6)
    total = 36
    # Обчислюємо ймовірності
    return {s: ways[s] / total for s in ways}
# Побудуємо графіки
def plot_probabilities(simulated, analytical):
    sums = list(simulated.keys())
    sim_values = list(simulated.values())
    ana_values = list(analytical.values())
    plt.figure(figsize=(10, 6))
    # Стовпчики Монте-Карло
    plt.bar(sums, sim_values, alpha=0.6, label="Монте‑Карло")
    # Лінія аналітичних значень
    plt.plot(sums, ana_values, color="red", marker="o", label="Аналітичні")
    plt.xlabel("Сума на кубиках")
    plt.ylabel("Ймовірність")
    plt.title("Порівняння Монте‑Карло та аналітичних ймовірностей")
    plt.legend()
    plt.grid(True)
    plt.show()


# Реалізація програми
# Запуск симуляції
sums_count, probabilities = monte_carlo_dice_simulation()
# Отримання аналітичних значень
analytical = analytical_probabilities()
# Формування таблиці для виводу
df = pd.DataFrame({
    "Сума": list(probabilities.keys()),
    "Ймовірність (Монте‑Карло)": list(probabilities.values()),
    "Ймовірність (аналітична)": [analytical[s] for s in probabilities.keys()]
})
print(df)
# Побудова графіка
plot_probabilities(probabilities, analytical)
