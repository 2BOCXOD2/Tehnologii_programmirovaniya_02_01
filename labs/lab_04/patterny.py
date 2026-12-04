# Лабораторная работа №4 -------------------------------------------------------------------------------------------------------

# №1: Паттерн "стратегия" ======================================================================================================


from abc import ABC, abstractmethod

# --- Интерфейс стратегии ---

class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float):
        ...


# --- Конкретные стратегии ---

class CardPayment(PaymentStrategy):
    def pay(self, amount: float):
        return f"Оплачено картой {amount:.2f} руб."

class CryptoPayment(PaymentStrategy):
    def pay(self, amount: float):
        return f"Оплачено по СБП {amount:.2f} руб."

class CashPayment(PaymentStrategy):
    def pay(self, amount: float):
        return f"Оплачено наличными {amount:.2f} руб."


# --- Контекст ---

class Order:
    def __init__(self, total: float):
        self.total = total
        self._strategy: PaymentStrategy

    def set_strategy(self, strategy: PaymentStrategy):
        self._strategy = strategy

    def checkout(self):
        if self._strategy is None:
            raise ValueError("Способ оплаты не выбран")
        return self._strategy.pay(self.total)


# --- Использование ---

print("\n----------------- Паттерн №1: Strategy (Стратегия) -----------------\n")
order = Order(1500.0)
for strategy in (CardPayment(), CryptoPayment(), CashPayment()):
    order.set_strategy(strategy)
    print(order.checkout())







# №2: Паттерн Responsibility chain (цепочка обязанностей) =======================================================================

from abc import ABC, abstractmethod

class Logger(ABC):
    def __init__(self):
        self._next: Logger | None = None

    def set_next(self, nxt: "Logger"):
        self._next = nxt
        return nxt

    @abstractmethod
    def handle(self, level: str, message: str):
        ...

class DebugLogger(Logger):
    def handle(self, level, message):
        if level == "DEBUG":
             print(f"[DEBUG] {message}")
        elif self._next:
            self._next.handle(level, message)

class InfoLogger(Logger):
    def handle(self, level, message):
        if level == "INFO":
            print(f"[INFO] {message}")
        elif self._next:
            self._next.handle(level, message)

class ErrorLogger(Logger):
    def handle(self, level, message):
        if level == "ERROR":
             print(f"[ERROR] {message}")
        elif self._next:
            self._next.handle(level, message)


# --- Сборка цепочки: DEBUG → INFO → ERROR ---

chain = DebugLogger()
chain.set_next(InfoLogger()).set_next(ErrorLogger())

print("\n----------------- Паттерн №2: Responsibility chain (Цепочка обязанностей) -----------------\n")

chain.handle("INFO", "Пользователь вошёл в систему")
chain.handle("DEBUG", "Кэш очищен")
chain.handle("ERROR", "Не удалось подключиться к БД")
chain.handle("WARN", "Подозрительная активность")




# №3: Итератор (Iterator) ======================================================================================================

from collections.abc import Iterable, Iterator

# --- Собственный итератор по списку ---

class MenuIterator(Iterator):
    def __init__(self, items: list[str]):
        self._items = items
        self._idx = 0

    def __next__(self):
        if self._idx >= len(self._items):
            raise StopIteration
        item = self._items[self._idx]
        self._idx += 1
        return item

class Menu(Iterable):
    def __init__(self, dishes: list[str]):
        self._dishes = dishes
    
    def __iter__(self):
        return MenuIterator(self._dishes)


# --- Использование: for работает как с обычным списком ---
print("\n----------------- Паттерн №3: Iterator (Итератор) -----------------\n")
menu = Menu(["Борщ", "Пельмени", "Компот", "Салат"])
for dish in menu:
    print(f"— {dish}")

# Тот же итератор вручную — видно, что __next__ вызывается по шагам
it = iter(menu)
print(next(it)) # Борщ
print(next(it)) # Пельмени