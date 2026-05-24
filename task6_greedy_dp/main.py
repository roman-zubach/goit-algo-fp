items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items, budget):
    sorted_items = sorted(
        items.items(),
        key=lambda x: x[1]['calories'] / x[1]['cost'],
        reverse=True
    )
    selected = []
    total_cost = 0
    for name, data in sorted_items:
        if total_cost + data['cost'] <= budget:
            selected.append(name)
            total_cost += data['cost']
    total_calories = sum(items[n]['calories'] for n in selected)
    return selected, total_cost, total_calories


def dynamic_programming(items, budget):
    names = list(items.keys())
    costs = [items[n]['cost'] for n in names]
    calories = [items[n]['calories'] for n in names]
    n = len(names)

    dp = [[0] * (budget + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(budget + 1):
            dp[i][w] = dp[i - 1][w]
            if costs[i - 1] <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - costs[i - 1]] + calories[i - 1])

    selected = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(names[i - 1])
            w -= costs[i - 1]
    selected.reverse()

    total_cost = sum(items[n]['cost'] for n in selected)
    total_calories = sum(items[n]['calories'] for n in selected)
    return selected, total_cost, total_calories


if __name__ == "__main__":
    budget = 100

    g_items, g_cost, g_cal = greedy_algorithm(items, budget)
    dp_items, dp_cost, dp_cal = dynamic_programming(items, budget)

    print(f"Бюджет: {budget}\n")

    print("Жадібний алгоритм:")
    print(f"  Страви: {', '.join(g_items)}")
    print(f"  Вартість: {g_cost}, Калорії: {g_cal}")

    print("\nДинамічне програмування:")
    print(f"  Страви: {', '.join(dp_items)}")
    print(f"  Вартість: {dp_cost}, Калорії: {dp_cal}")

    if dp_cal > g_cal:
        print(f"\nDP дало кращий результат на {dp_cal - g_cal} калорій")
    elif dp_cal == g_cal:
        print("\nОбидва алгоритми дали однаковий результат")
