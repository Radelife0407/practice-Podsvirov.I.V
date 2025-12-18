# Система тестирования нескольких компьютеров
print("=" * 50)
print("ТЕСТИРОВАНИЕ КОМПЬЮТЕРОВ В РЕМОНТЕ")
print("=" * 50)

# Ввод количества компьютеров
num_computers = int(input("Сколько компьютеров нужно протестировать? "))

computers = []

# Ввод информации о каждом компьютере
for i in range(num_computers):
    print(f"\n--- Компьютер №{i+1} ---")
    model = input("Модель компьютера: ")
    problem = input("Опишите проблему: ")
    hours = float(input("Сколько часов занимает ремонт? "))
    
    computers.append({
        "номер": i+1,
        "модель": model,
        "проблема": problem,
        "часы": hours
    })

# Вывод результатов тестирования
print("\n" + "=" * 50)
print("РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ:")
print("=" * 50)

total_hours = 0
for comp in computers:
    print(f"\nКомпьютер {comp['номер']}: {comp['модель']}")
    print(f"Проблема: {comp['проблема']}")
    print(f"Время ремонта: {comp['часы']} часов")
    
    # Рекомендации в зависимости от времени ремонта
    if comp['часы'] > 15:
        print("Статус: ⚠️ Сложный ремонт")
    elif comp['часы'] > 10:
        print("Статус: 🔧 Средняя сложность")
    else:
        print("Статус: ✅ Простой ремонт")
    
    total_hours += comp['часы']

print("\n" + "=" * 50)
print(f"ИТОГО: {num_computers} компьютеров")
print(f"Общее время ремонта: {total_hours} часов")
print(f"Среднее время на компьютер: {total_hours/num_computers:.1f} часов")