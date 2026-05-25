# Завдання 3. Дерева, алгоритм Дейкстри

# Розробити алгоритм Дейкстри для знаходження найкоротших шляхів у зваженому графі
# з використанням бінарної купи, включаючи створення графа, використання піраміди
# для оптимізації вибору вершин та обчислення найкоротших шляхів від початкової вершини 
# до всіх інших.

import heapq  
import matplotlib.pyplot as plt
import networkx as nx

# Функція алгоритму Дейкстри
def dijkstra(graph, start):
    # Створюємо словник відстаней: спочатку всі нескінченні
    distances = {vertex: float('inf') for vertex in graph}

    # Відстань до стартової вершини = 0
    distances[start] = 0

    # Черга з пріоритетом (мін-купа)
    # Кладемо кортеж (відстань, вершина)
    heap = [(0, start)]

    # Поки купа не порожня — обробляємо вершини
    while heap:
        # Дістаємо вершину з найменшою відстанню
        current_distance, current_vertex = heapq.heappop(heap)

        # Якщо ця відстань вже не актуальна — пропускаємо
        if current_distance > distances[current_vertex]:
            continue

        # Перебираємо сусідів поточної вершини
        for neighbor, weight in graph[current_vertex]:
            # Обчислюємо нову потенційну відстань
            distance = current_distance + weight

            # Якщо знайшли коротший шлях — оновлюємо
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                # Додаємо сусіда в купу з новою відстанню
                heapq.heappush(heap, (distance, neighbor))

    # Повертаємо словник найкоротших відстаней
    return distances

# Приклад графа у вигляді списків суміжності
graph = {
    "A": [("B", 5), ("C", 1)],
    "B": [("A", 5), ("C", 2), ("D", 1)],
    "C": [("A", 1), ("B", 2), ("D", 4)],
    "D": [("B", 1), ("C", 4)]
}
# Запускаємо алгоритм і виводимо результат
result = dijkstra(graph, "A")
print("Найкоротші відстані від вершини A:")
for vertex, dist in result.items():
    print(f"{vertex}: {dist}")


def visualize_graph(graph):
    G = nx.Graph()
    # Додаємо вершини та ребра
    for v in graph:
        for neighbor, weight in graph[v]:
            G.add_edge(v, neighbor, weight=weight)
    pos = nx.spring_layout(G, seed=42)  # красиве розташування
    plt.figure(figsize=(8, 6))
    nx.draw(
        G, pos,
        with_labels=True,
        node_size=2000,
        node_color="#87CEFA",
        font_size=14,
        font_weight="bold",
        edge_color="#555"
    )
    # Малюємо ваги ребер
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
    plt.title("Граф для алгоритму Дейкстри")
    plt.show()
visualize_graph(graph)