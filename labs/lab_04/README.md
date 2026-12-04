# Лабораторная работа №4
## Strategy (Стратегия)
### Пример использования
```python
print("\n----------------- Паттерн №1: Strategy (Стратегия) -----------------\n")
order = Order(1500.0)
for strategy in (CardPayment(), CryptoPayment(), CashPayment()):
    order.set_strategy(strategy)
    print(order.checkout())
```
## Результат теста:
![01](https://github.com/2BOCXOD2/Tehnologii_programmirovaniya_02_01/blob/main/images/lab_04/1.PNG)


## Responsibility chain (Цепочка обязанностей)
```python
chain = DebugLogger()
chain.set_next(InfoLogger()).set_next(ErrorLogger())

print("\n----------------- Паттерн №2: Responsibility chain (Цепочка обязанностей) -----------------\n")

chain.handle("INFO", "Пользователь вошёл в систему")
chain.handle("DEBUG", "Кэш очищен")
chain.handle("ERROR", "Не удалось подключиться к БД")
chain.handle("WARN", "Подозрительная активность")
```
## Результат теста:
![02](https://github.com/2BOCXOD2/Tehnologii_programmirovaniya_02_01/blob/main/images/lab_04/2.PNG)


## Iterator (Итератор)
```python
# --- Использование: for работает как с обычным списком ---
print("\n----------------- Паттерн №3: Iterator (Итератор) -----------------\n")
menu = Menu(["Борщ", "Пельмени", "Компот", "Салат"])
for dish in menu:
    print(f"— {dish}")

# Тот же итератор вручную — видно, что __next__ вызывается по шагам
it = iter(menu)
print(next(it)) # Борщ
print(next(it)) # Пельмени
```
## Результат теста:
![03](https://github.com/2BOCXOD2/Tehnologii_programmirovaniya_02_01/blob/main/images/lab_04/3.PNG)