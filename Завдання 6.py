# Завдання 6.
# Написати програму, яка використовує два підходи - жадібний алгоритм
# та алгоритм динамічного програмування для розв'язання задачі вибору
# їжі з найбільшою сумарною калорійністю в межах обмеженого бюджету.

import matplotlib.pyplot as plt

# Кожен вид їжі має вказану вартість і калорійність. Дані про їжу представлені 
# у вигляді словника, де ключ — назва страви, а значення — це словник з вартістю 
# та калорійністю
items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

# Жадібний алгоритм
def greedy_algorithm(items, budget):
    # Сортуємо страви за співвідношенням калорії/ціна (найвигідніші — першими)
    sorted_items = sorted(
        items.items(),
        key=lambda x: x[1]["calories"] / x[1]["cost"],
        reverse=True
    )
    total_cal = 0     # Загальна кількість калорій
    spent = 0         # Витрачений бюджет
    chosen = []       # Обрані страви
    # Перебираємо страви у порядку вигідності
    for name, data in sorted_items:
        # Якщо можемо дозволити — беремо
        if data["cost"] <= budget - spent:
            chosen.append(name)
            spent += data["cost"]
            total_cal += data["calories"]
    return total_cal, spent, chosen

# Алгоритм динамічного програмування (0/1 knapsack)
def dynamic_programming(items, budget):
    names = list(items.keys())  # Список назв страв
    n = len(names)
    # dp[i][b] — максимальні калорії, які можна отримати,
    # використовуючи перші i страв і бюджет b
    dp = [[0] * (budget + 1) for _ in range(n + 1)]
    # Заповнюємо таблицю
    for i in range(1, n + 1):
        name = names[i - 1]
        cost = items[name]["cost"]
        cal = items[name]["calories"]
        for b in range(budget + 1):
            if cost > b:
                # Страву взяти не можемо — залишаємо попереднє значення
                dp[i][b] = dp[i - 1][b]
            else:
                # Вибираємо максимум: взяти чи не взяти страву
                dp[i][b] = max(
                    dp[i - 1][b],              # не беремо
                    dp[i - 1][b - cost] + cal  # беремо
                )
    # Відновлюємо список обраних страв
    result = []
    b = budget
    spent = 0
    for i in range(n, 0, -1):
        # Якщо значення змінилося — цю страву взяли
        if dp[i][b] != dp[i - 1][b]:
            name = names[i - 1]
            result.append(name)
            spent += items[name]["cost"]
            b -= items[name]["cost"]
    return dp[n][budget], spent, result

# Реалізація
budget = 100

print("=== Жадібний алгоритм ===")
cal_greedy, spent_greedy, chosen_greedy = greedy_algorithm(items, budget)
print("Обрані страви:", chosen_greedy)
print("Калорії:", cal_greedy)
print("Витрачено:", spent_greedy)

cal_dp, spent_dp, chosen_dp = dynamic_programming(items, budget)

print("\n=== Динамічне програмування ===")
print("Обрані страви:", chosen_dp)
print("Калорії:", cal_dp)
print("Витрачено:", spent_dp)



# Дані з виконання алгоритмів
labels = ["Greedy", "Dynamic Programming"]
calories = [cal_greedy, cal_dp]
spent_money = [spent_greedy, spent_dp]

# Графік калорій
plt.figure(figsize=(8, 5))
plt.bar(labels, calories, color=["orange", "green"])
plt.title("Порівняння калорійності: Greedy vs DP")
plt.ylabel("Калорії")
plt.show()

# Графік витрат
plt.figure(figsize=(8, 5))
plt.bar(labels, spent_money, color=["orange", "green"])
plt.title("Порівняння витрат: Greedy vs DP")
plt.ylabel("Витрачено грошей")
plt.show()
