prices = [float(item) for item in input("Введіть ціни акцій через пробіл: ").split()]
window = int(input("Введіть розмір вікна: "))

if window <= 0 or window > len(prices):
    print("Помилка: розмір вікна має бути від 1 до кількості цін")
else:
    window_sum = 0.0
    for i in range(window):
        window_sum += prices[i]

    best_sum = window_sum
    worst_sum = window_sum
    best_start = 0
    worst_start = 0

    print(f"Вікно 1 (ціни {1}-{window}): середнє = {window_sum / window:.2f}")

    for start in range(1, len(prices) - window + 1):
        window_sum += prices[start + window - 1] - prices[start - 1]
        print(f"Вікно {start + 1} (ціни {start + 1}-{start + window}): середнє = {window_sum / window:.2f}")
        if window_sum > best_sum:
            best_sum = window_sum
            best_start = start
        if window_sum < worst_sum:
            worst_sum = window_sum
            worst_start = start

    print(f"Найвище середнє: {best_sum / window:.2f} (вікно {best_start + 1})")
    print(f"Найнижче середнє: {worst_sum / window:.2f} (вікно {worst_start + 1})")
    print(f"Розмах середніх: {(best_sum - worst_sum) / window:.2f}")