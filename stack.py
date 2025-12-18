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