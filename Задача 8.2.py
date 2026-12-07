consumption = [float(item) for item in input("Введіть споживання за періоди через пробіл: ").split()]
limit = float(input("Введіть ліміт споживання для діапазону: "))
queries = int(input("Введіть кількість запитів: "))

prefix = [0.0]
for value in consumption:
    prefix.append(prefix[-1] + value)

for _ in range(queries):
    left, right = map(int, input("Введіть межі діапазону (від і до, нумерація з 1): ").split())
    if left < 1 or right > len(consumption) or left > right:
        print(f"Діапазон {left}-{right}: некоректні межі")
        continue
    total = prefix[right] - prefix[left - 1]
    status = "перевищує ліміт" if total > limit else "в межах ліміту"
    print(f"Діапазон {left}-{right}: сума = {total:g}, {status}")