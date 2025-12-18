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