## Отчёт по ПП.01 «Разработка модулей программного обеспечения компьютерных систем».
# Выполнена Подсвировым Иваном Владимировичем.
# Код cost_counter.py
```Python
a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
print(f"Сложение: {a + b}")
print(f"Вычитание: {a - b}")
print(f"Умножение: {a * b}")
print(f"Деление: {a / b}")
```

# Код if_else.py
```Python
# Система проверки работоспособности компьютера
print("=" * 50)
print("СИСТЕМА ДИАГНОСТИКИ КОМПЬЮТЕРА")
print("=" * 50)

# Ввод данных от пользователя
cpu_temp = float(input("Введите температуру процессора (°C): "))
ram_usage = float(input("Введите использование оперативной памяти (%): "))
hdd_space = float(input("Введите свободное место на диске (ГБ): "))

print("\n" + "=" * 50)
print("РЕЗУЛЬТАТЫ ДИАГНОСТИКИ:")
print("=" * 50)

# Проверка температуры процессора
if cpu_temp > 90:
    print("❌ КРИТИЧЕСКО! Температура процессора слишком высокая!")
    print("   Действие: Немедленно выключить компьютер")
elif cpu_temp > 80:
    print("⚠️  ВНИМАНИЕ! Температура процессора высокая")
    print("   Действие: Почистить от пыли, заменить термопасту")
elif cpu_temp > 60:
    print("ℹ️  Нормально! Температура в допустимых пределах")
else:
    print("✅ Отлично! Температура оптимальная")

# Проверка оперативной памяти
if ram_usage > 90:
    print("\n⚠️  ВНИМАНИЕ! Оперативная память почти заполнена")
    print("   Действие: Закрыть ненужные программы")
elif ram_usage > 70:
    print("\nℹ️  Нормально! Память используется активно")
else:
    print("\n✅ Отлично! Оперативная память в норме")

# Проверка места на диске
if hdd_space < 10:
    print("\n❌ КРИТИЧЕСКО! Мало места на диске")
    print("   Действие: Очистить диск от ненужных файлов")
elif hdd_space < 50:
    print("\n⚠️  ВНИМАНИЕ! Свободного места становится мало")
    print("   Действие: Рекомендуется очистка диска")
else:
    print("\n✅ Отлично! Свободного места достаточно")
```
# Код for_each.py
```Python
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
```
# Код case.py
```Python
# Система выбора типа ремонта
print("=" * 50)
print("ВЫБОР ТИПА РЕМОНТА")
print("=" * 50)

print("Доступные типы ремонта:")
print("1. Замена жесткого диска")
print("2. Чистка от пыли")
print("3. Установка операционной системы")
print("4. Замена термопасты")
print("5. Диагностика неисправности")
print("6. Восстановление данных")

# Ввод выбора пользователя
choice = input("\nВыберите номер типа ремонта (1-6): ")

# Обработка выбора
match choice:
    case "1":
        print("\nВы выбрали: Замена жесткого диска")
        print("Стоимость: 1500 руб.")
        print("Время: 1 час")
        print("Необходимые детали: Новый жесткий диск")
        
        hdd_type = input("Какой тип диска нужен (HDD/SSD)? ")
        capacity = input("Какой объем диска (ГБ)? ")
        
        print(f"\nЗаказан {hdd_type} диск объемом {capacity} ГБ")
        
    case "2":
        print("\nВы выбрали: Чистка от пыли")
        print("Стоимость: 800 руб.")
        print("Время: 30 минут")
        print("Необходимые материалы: Сжатый воздух, кисточки")
        
    case "3":
        print("\nВы выбрали: Установка операционной системы")
        os_type = input("Какую ОС установить (Windows/Linux)? ")
        
        if os_type.lower() == "windows":
            version = input("Какую версию Windows (10/11)? ")
            print(f"Установка Windows {version}: 2000 руб.")
        else:
            distro = input("Какой дистрибутив Linux (Ubuntu/Fedora)? ")
            print(f"Установка {distro}: 1500 руб.")
        
    case "4":
        print("\nВы выбрали: Замена термопасты")
        print("Стоимость: 500 руб.")
        print("Время: 20 минут")
        
        quality = input("Использовать обычную или премиум термопасту? ")
        if quality.lower() == "премиум":
            print("Доплата за премиум термопасту: +300 руб.")
        
    case "5":
        print("\nВы выбрали: Диагностика неисправности")
        print("Стоимость: 1000 руб.")
        print("Время: 1-2 часа")
        
        symptoms = input("Опишите симптомы проблемы: ")
        print(f"Будет проведена диагностика: {symptoms}")
        
    case "6":
        print("\nВы выбрали: Восстановление данных")
        print("Стоимость: от 3000 руб.")
        print("Время: 2-8 часов")
        
        device = input("С какого устройства восстановить данные (HDD/SSD/USB)? ")
        print(f"Восстановление с {device} устройства")
        
    case _:
        print("\n❌ Ошибка: неверный выбор!")
        print("Пожалуйста, выберите число от 1 до 6")
```
# Код arrays.py
```Python
# Система поиска запчастей на складе
print("=" * 50)
print("ПОИСК ЗАПЧАСТЕЙ НА СКЛАДЕ")
print("=" * 50)

# База данных запчастей
parts = [
    {"название": "Оперативная память DDR4 8GB", 
     "артикул": "MEM001", 
     "количество": 15, 
     "цена": 2500},
    
    {"название": "SSD 500GB", 
     "артикул": "SSD001", 
     "количество": 8, 
     "цена": 4500},
     
    {"название": "Блок питания 600W", 
     "артикул": "PSU001", 
     "количество": 5, 
     "цена": 3500},

    {"название": "Материнская плата B460", 
     "артикул": "MB001", 
     "количество": 4, 
     "цена": 8000},

    {"название": "Видеокарта GTX 1660", 
     "артикул": "GPU001", 
     "количество": 2, 
     "цена": 18000}
     ]

# Поиск запчастей
while True:
    print("\n--- МЕНЮ ПОИСКА ---")
    print("1. Поиск по названию")
    print("2. Поиск по артикулу")
    print("3. Показать все запчасти")
    print("4. Проверить наличие детали для ремонта")
    print("5. Выход")
    
    choice = input("\nВыберите действие (1-5): ")
    
    if choice == "1":
        # Поиск по названию
        search_name = input("Введите название детали для поиска: ").lower()
        found = []
        
        for part in parts:
            if search_name in part["название"].lower():
                found.append(part)
        
        if found:
            print(f"\nНайдено {len(found)} деталей:")
            for part in found:
                status = "✅ В наличии" if part["количество"] > 0 else "❌ Нет в наличии"
                print(f"- {part['название']} ({part['артикул']})")
                print(f"  Количество: {part['количество']} шт. {status}")
                print(f"  Цена: {part['цена']} руб.")
        else:
            print("❌ Деталь не найдена")
    
    elif choice == "2":
        # Поиск по артикулу
        search_code = input("Введите артикул детали: ").upper()
        
        for part in parts:
            if part["артикул"] == search_code:
                print(f"\n✅ Найдена деталь:")
                print(f"Название: {part['название']}")
                print(f"Артикул: {part['артикул']}")
                print(f"Количество: {part['количество']} шт.")
                print(f"Цена: {part['цена']} руб.")
                break
        else:
            print("❌ Деталь с таким артикулом не найдена")
    
    elif choice == "3":
        # Показать все запчасти
        print("\n ВСЕ ЗАПЧАСТИ НА СКЛАДЕ:")
        print("-" * 50)
        
        total_value = 0
        for part in parts:
            status = "✅" if part["количество"] > 0 else "❌"
            value = part["количество"] * part["цена"]
            total_value += value
            print(f"{status} {part['название']:<30} {part['количество']:>3} шт. {part['цена']:>6} руб.")
        
        print("-" * 50)
        print(f"Общая стоимость запасов: {total_value} руб.")
    
    elif choice == "4":
        # Проверка наличия для ремонта
        repair_parts = input("Введите список деталей для ремонта (через запятую): ").split(',')
        
        print("\n🔍 ПРОВЕРКА НАЛИЧИЯ ДЕТАЛЕЙ:")
        all_available = True
        
        for item in repair_parts:
            item = item.strip().lower()
            found = False
            
            for part in parts:
                if item in part["название"].lower() or item == part["артикул"].lower():
                    if part["количество"] > 0:
                        print(f"✅ {part['название']}: {part['количество']} шт. в наличии")
                    else:
                        print(f"❌ {part['название']}: нет в наличии")
                        all_available = False
                    found = True
                    break
            
            if not found:
                print(f"❌ '{item}': не найдена в базе данных")
                all_available = False
        
        if all_available:
            print("\n🎉 Все детали в наличии! Можно начинать ремонт.")
        else:
            print("\n⚠️  Некоторые детали отсутствуют. Нужно заказать.")
    
    elif choice == "5":
        print("Выход из системы поиска...")
        break
    
    else:
        print("❌ Неверный выбор. Попробуйте снова.")
```
# Код stack.py
```Python
# Система управления очередью ремонта
print("=" * 50)
print("СИСТЕМА ОЧЕРЕДИ РЕМОНТА")
print("=" * 50)

# Стек заявок на ремонт
repair_stack = []
completed_repairs = []

while True:
    print("\n--- МЕНЮ УПРАВЛЕНИЯ ОЧЕРЕДЬЮ ---")
    print("1. Добавить заявку на ремонт")
    print("2. Взять следующую заявку в работу")
    print("3. Завершить текущую заявку")
    print("4. Показать все заявки")
    print("5. Показать историю завершенных заявок")
    print("6. Отменить последнюю добавленную заявку")
    print("7. Выход")
    
    choice = input("\nВыберите действие (1-7): ")
    
    if choice == "1":
        # Добавление заявки
        print("\n НОВАЯ ЗАЯВКА НА РЕМОНТ")
        
        customer = input("ФИО клиента: ")
        device = input("Устройство (например: Ноутбук ASUS): ")
        problem = input("Описание проблемы: ")
        priority = input("Приоритет (высокий/средний/низкий): ")
        
        # Создаем заявку
        repair = {
            "номер": len(repair_stack) + 1,
            "клиент": customer,
            "устройство": device,
            "проблема": problem,
            "приоритет": priority,
            "статус": "ожидает",
            "дата": "сегодня"
        }
        
        # Добавляем в стек в зависимости от приоритета
        if priority == "высокий":
            repair_stack.insert(0, repair)  # В начало стека
            print(f"✅ Заявка №{repair['номер']} добавлена В ПЕРВУЮ ОЧЕРЕДЬ")
        else:
            repair_stack.append(repair)  # В конец стека
            print(f"✅ Заявка №{repair['номер']} добавлена в очередь")
    
    elif choice == "2":
        # Взятие заявки в работу
        if repair_stack:
            current_repair = repair_stack.pop(0)  # Берем первую заявку
            current_repair["статус"] = "в работе"
            current_repair["начало"] = "сейчас"
            
            print("\n🔧 ВЗЯТА В РАБОТУ:")
            print(f"Заявка №{current_repair['номер']}")
            print(f"Клиент: {current_repair['клиент']}")
            print(f"Устройство: {current_repair['устройство']}")
            print(f"Проблема: {current_repair['проблема']}")
        else:
            print("❌ Очередь пуста. Нет заявок на ремонт.")
    
    elif choice == "3":
        # Завершение заявки
        if not repair_stack:
            print("❌ Нет текущих заявок в работе.")
        else:
            repair = repair_stack[0]  # Предполагаем, что первая в работе
            
            result = input(f"Завершить заявку №{repair['номер']}? (да/нет): ")
            
            if result.lower() == "да":
                completed = repair_stack.pop(0)
                completed["статус"] = "завершена"
                completed["завершение"] = "сейчас"
                
                cost = input("Введите стоимость ремонта (руб.): ")
                completed["стоимость"] = cost
                
                completed_repairs.append(completed)
                print(f"✅ Заявка №{completed['номер']} завершена. Стоимость: {cost} руб.")
            else:
                print("Заявка не завершена.")
    
    elif choice == "4":
        # Показать все заявки
        if repair_stack:
            print("\n ТЕКУЩИЕ ЗАЯВКИ:")
            print("-" * 60)
            
            for i, repair in enumerate(repair_stack):
                status = "⏳" if repair["статус"] == "ожидает" else "🔧"
                priority = "🔥" if repair["приоритет"] == "высокий" else "📋"
                print(f"{status} Заявка №{repair['номер']}: {repair['устройство']}")
                print(f"   Клиент: {repair['клиент']}")
                print(f"   Проблема: {repair['проблема']}")
                print(f"   Приоритет: {priority} {repair['приоритет']}")
                print(f"   Статус: {repair['статус']}")
                if i < len(repair_stack) - 1:
                    print("   " + "-" * 40)
        else:
            print(" Очередь заявок пуста")
    
    elif choice == "5":
        # Показать историю
        if completed_repairs:
            print(f"\n ИСТОРИЯ ЗАВЕРШЕННЫХ ЗАЯВОК ({len(completed_repairs)}):")
            print("-" * 60)
            
            total_income = 0
            for repair in completed_repairs:
                print(f"✅ Заявка №{repair['номер']}: {repair['устройство']}")
                print(f"   Клиент: {repair['клиент']}")
                print(f"   Стоимость: {repair.get('стоимость', 'не указана')} руб.")
                print("   " + "-" * 40)
                
                if 'стоимость' in repair and repair['стоимость'].isdigit():
                    total_income += int(repair['стоимость'])
            
            print(f"\n ОБЩАЯ ВЫРУЧКА: {total_income} руб.")
        else:
            print(" История заявок пуста")
    
    elif choice == "6":
        # Отмена последней добавленной заявки
        if repair_stack:
            last_repair = repair_stack.pop()
            print(f"  Отменена последняя заявка: №{last_repair['номер']}")
            print(f"   Клиент: {last_repair['клиент']}")
            print(f"   Устройство: {last_repair['устройство']}")
        else:
            print("❌ Очередь пуста. Нечего отменять.")
    
    elif choice == "7":
        print("Выход из системы управления...")
        print(f"Всего заявок в очереди: {len(repair_stack)}")
        print(f"Завершено заявок: {len(completed_repairs)}")
        break
    
    else:
        print("❌ Неверный выбор. Попробуйте снова.")
```

<img src="img/scr1.png" alt="Скриншот 1">
<img src="img/scr2.png" alt="Скриншот 2">
<img src="img/scr3.png" alt="Скриншот 3">
<img src="img/scr4.png" alt="Скриншот 4">
<img src="img/scr5.png" alt="Скриншот 5">
<img src="img/scr6.png" alt="Скриншот 6">




