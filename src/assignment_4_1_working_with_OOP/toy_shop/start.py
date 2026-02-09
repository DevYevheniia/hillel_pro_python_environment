# Створіть примітивну систему управління магазином.
# Ваша програма повинна дозволяти керувати інформацією про товари, замовлення та клієнтів.
#
# Завдання 1: Створення класів
#
# текст з умови :

# Клас Product:
#
# Атрибути: назва, категорія (наприклад, "м'яка іграшка", "конструктор"), ціна, кількість на складі.
# Методи:
# Метод для зміни ціни.
# Метод для зміни кількості на складі.
import json
from decimal import Decimal, InvalidOperation


class Product:
    """
    Клас представляє товар в магазині

    Attributes:
        id (str): Унікальний ідентифікатор товару, додала його
        через роботу з файлами в другому завданні
        name (str): Назва товару
        category (str): Категорія (наприклад "toy", "construction set")
        price (Decimal): Ціна товару (використовую Decimal для точності)
        quantity_in_stock (int): Кількість товару на складі
    """
    def __init__(
        self,
        id: str,
        name: str,
        category: str,
        price: Decimal,
        quantity_in_stock: int
    ) -> None:
        # перевіряємо, чи ціна більша за нуль
        # Це допоможе коли хтось випадково вказує від'ємну ціну
        if price <= 0:
            raise ValueError("Price must be greater than 0")

        # кількість на складі не може бути від'ємною
        # нуль можна - буде значити, що товар просто відсутній на складі
        if quantity_in_stock < 0:
            raise ValueError("Quantity cannot be negative")

        # Далі ініціалізую атрибути об'єкта
        # self -це посилання на поточний! екземпляр класу
        self.id = id
        self.name = name
        self.category = category
        self.price = price
        self.quantity_in_stock = quantity_in_stock

    def change_price(self, new_price: Decimal) -> None:
        """
         Змінює ціну товару.

        Args:
        new_price: Нова ціна товару

        Raises:
        ValueError: Якщо нова ціна <= 0
        """
        # Знову перевіряю валідність. ціна має бути позитивною
        # Зайва перевірка -не зайва
        if new_price <= 0:
            raise ValueError("Price must be greater than 0")

        # Оновлюємо атрибут ціни
        self.price = new_price

    def change_quantity_in_stock(self, new_quantity_in_stock: int) -> None:
        """
          Змінює кількість товару на складі.

          Args:
              new_quantity_in_stock: Нова кількість

          Raises:
              ValueError: Якщо кількість < 0
          """
        if new_quantity_in_stock < 0:
            raise ValueError("Quantity cannot be negative")
        self.quantity_in_stock = new_quantity_in_stock

    def decrease_stock(self, quantity: int) -> None:
        """
           Зщбимо інкапсуляцію.
           Функція зменшить кількість товару на складі (якщо є продаж).

           Args:
               quantity: Скільки одиниць потрібно зняти зі складу

           Raises:
               ValueError: Якщо quantity <= 0 або недостатньо товару на складі
           """
        # Перевірка на -не можна зняти зі складу нуль або від'ємну кількість
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")

        # Перевіряю чи вистачає товару на складі
        # Це захищає від "продажу" того, чого немає
        if self.quantity_in_stock < quantity:
            raise ValueError(
                f"Out of stock. Available: {self.quantity_in_stock}"
            )

        # Віднімаю продану кількість від залишку
        # оптимізувала self.quantity_in_stock = self.quantity_in_stock - quantity
        self.quantity_in_stock -= quantity


class OrderItem:
    """
        Цього класу немає за умовою завдання.
        Додаю цей клас, щоб можна було представити один товар в замовленні.
        - Product - це товар у каталозі. Значить його ціну можна змінити.
        - OrderItem - це товар у конкретному замовленні. і при створенні цього класу я фіксую ціну

        Attributes:
            product (Product): Посилання на товар з каталогу
            quantity (int): Кількість одиниць цього товару в замовленні
            price_at_order (Decimal): Ціна на момент! замовлення(ось саме для цього)
        """
    def __init__(self, product: Product, quantity: int) -> None:
        """
        Створює позицію в замовленні

        Args:
        product: Товар з каталогу
        quantity: Кількість одиниць

        Raises:
        ValueError: Якщо quantity <= 0
        """

        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")

        self.product = product
        self.quantity = quantity
        # Саме тут фіксуємо ціну на момент замовлення
        # Якщо ціна в каталозі зміниться, замовлення залишиться зі старою ціною
        self.price_at_order = product.price

    def increase_quantity(self, quantity: int) -> None:
        """
        Збільшує кількість товару в цій позиції замовлення.
        Використовується, коли клієнт додає ще одиниць того ж товару.

       Args:
       quantity: Скільки одиниць додати

       Raises:
       ValueError: Якщо quantity <= 0
       """
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")
        # лптимізація від self.quantity = self.quantity + quantity
        self.quantity += quantity

    def get_subtotal(self) -> Decimal:
        """
        Обчислює вартість цієї позиції (ціна × кількість).

        Returns:
        Decimal: Загальна вартість цієї позиції замовлення
        """
        # Множимо ціну (на момент замовлення) на кількість
        return self.price_at_order * self.quantity

# текст з умови :
#
# Клас Order:
#
# Атрибути: список товарів, загальна сума замовлення.
# Методи:
# Метод для додавання товару до замовлення.
# Метод для обчислення загальної суми замовлення.

class Order:
    """
    Клас, що представляє замовлення клієнта.

    Attributes:
    order_id (str | None): Унікальний номер замовлення
    items (list[OrderItem]): Список позицій у замовленні
    total_sum (Decimal): Загальна сума замовлення
    """

    def __init__(self, order_id: str | None) -> None:
        """
        Створює нове порожнє замовлення.

        Args:
        order_id: Унікальний номер замовлення (потрібне для другого завдання)
        """
        self.order_id = order_id
        # потрібен порожній список для зберігання позицій замовлення
        # list[OrderItem] це type hint, що вказує тип елементів списку
        # нагадую: Type hints — це спосіб явного вказання очікуваних типів
        # даних для змінних, аргументів функцій та значень, що повертаються
        self.items: list[OrderItem] = []
        # Ініціалізуємо суму нулем, але не просто 0, а
        # Decimal("0"), щоб працювати з грошовим типом
        self.total_sum = Decimal("0")

    def add_product(self, product: Product, quantity: int) -> None:
        """
        метод додає товар до замовлення.

        - Перевіряє валідність кількості
        - Зменшує залишок на складі (переносить в резерв)
       - Якщо такий товар вже є в замовленні тоді збільшує кількість
        - Якщо товару немає, тоді додає нову позицію
        - Перераховує загальну суму

        Args:
        product: Товар, який додаємо
        quantity: Кількість одиниць

        Raises:
        ValueError: Якщо quantity <= 0 або недостатньо товару на складі
        """
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")

        # спочатку намагаємось зняти товар зі складу
        # Якщо товару немає то викинеться помилка і додавання не відбудеться
        # Це для ситуації коли в замовленні є товар, якого немає на складі
        product.decrease_stock(quantity)

        # другим кроком пошукати, чи є цей товар у поточному замовленні
        existing_item = self._find_item(product)
        # Якщо знайшли - просто збільшуємо кількість
        if existing_item:
            existing_item.increase_quantity(quantity)
        else:
        # Якщо не знайшли то створюємо нову позицію в замовленні
            self.items.append(OrderItem(product, quantity))

        # Після будь-якої дії з іфами перераховуємо загальну суму
        self.calculate_total()

    def calculate_total(self) -> Decimal:
        """
        Обчислює загальну суму замовлення

        Проходить по всіх позиціях, підсумовує їх вартість

        Returns:
        Decimal: Загальна сума всього замовлення
        """
        # Починаємо з нуля щоб не було проблем
        total = Decimal("0")

        # Проходимо циклом по всіх позиціях замовлення
        # item - це кожен OrderItem зі списку self.items
        for item in self.items:
            # Додаємо вартість кожної позиції до загальної суми
            # пишу скорочення для total = total + item.get_subtotal()
            total += item.get_subtotal()

        # Зберігаємо результат в атрибуті об'єкта
        self.total_sum = total
        # і також повертаємо значення (для того якщо його потрібно відразу використати)
        return total

    def _find_item(self, product: Product) -> OrderItem | None:
        """
        Приватний метод для пошуку товару в замовленні.

        _ - Через підкреслювання вказуємо, що метод технічний, і його не варто викликати напряму ззовні класу
        така собі «джентльменська угода»

       Args:
       product: Товар, який шукаємо

       Returns:
       OrderItem | None: Знайдену позицію або None, якщо не знайдено
       """

        # Проходимо по всіх позиціях у замовленні
        for item in self.items:
            # Порівнюємо по id товарів (не по об'єктах)
            # допоможе якщо два різних об'єкти Product з однаковим id - це один товар
            if item.product.id == product.id:
                return item
            # Якщо нічого не знайшли повертаємо None
        return None


# текст з умови :
#
# Клас Customer:
#
# Атрибути: ім'я, електронна пошта, список замовлень.
# Методи:
# Метод для додавання нового замовлення.
class Customer:
    """
    Був змінений порядок створення класів, через роботу Customer з класом Order
    Чому я саме так вчинила: бо Python читає код зверху вниз, тому Order має бути визначений раніше, ніж клас клієнтів

    цей клас представляє клієнта магазину.

    Attributes:
        customer_id (str): Унікальний ідентифікатор клієнта який потрібний також для другого завдання
        name (str): Ім'я клієнта
        email (str): Електронна пошта клієнта
        orders (list[Order]): Історія всіх замовлень цього клієнта
    """
    def __init__(self, customer_id: str, name: str, email: str) -> None:
        """
        Створює нового клієнта.

        Args:
        customer_id: Унікальний ідентифікатор
        name: Ім'я клієнта
        email: Email для зв'язку
        """
        # Зберігаємо базову інформацію про клієнта
        self.customer_id = customer_id
        self.name = name
        self.email = email
        # Створюємо порожній список для замовлень
        # Коли клієнт тільки створився у нього ще небуде замовлень
        # list[Order] - type hint, показує що список зберігає об'єкти типу Order
        self.orders: list[Order] = []

    def add_order(self, new_order: Order) -> None:
        """
        Додає нове замовлення до історії клієнта.

        Це зв'язує замовлення з конкретним клієнтом.

        Args:
        new_order: Об'єкт замовлення, який потрібно додати

        Raises:
        ValueError: Якщо передано None замість Order
        """
        # Перевірка на None
        if new_order is None:
            raise ValueError("Order cannot be None")

        # Додаємо замовлення до списку
        self.orders.append(new_order)

##############################################################################
##############################################################################
##############################################################################
##############################################################################
##############################################################################

# Завдання 2: Взаємодія між класами
#
# Реалізуйте створення магазину за допомогою зчитування початкового стану клієнтів магазину,
# товарів і їх кількості з файлу (txt або xls, на вибір виконавція).

class ToyShopManager:
    """
    менеджер магазину іграшок.

    відповідає за:
    - завантаження даних з json файлів
    - зберігання товарів, клієнтів та замовлень
    - надання доступу до цих даних

    attributes:
        products (dict[str, product]): словник товарів, ключ - id товару
        customers (dict[str, customer]): словник клієнтів, ключ - id клієнта
        orders (dict[str, order]): словник замовлень, ключ - id замовлення
    """

    def __init__(self) -> None:
        """
        ініціалізує порожній магазин.
        створює три словники для зберігання даних.
        """
        self.products: dict[str, Product] = {}
        self.customers: dict[str, Customer] = {}
        self.orders: dict[str, Order] = {}

    def load_products(self, file_path: str) -> None:
        """
        завантажує товари з json файлів.

        Args:
            file_path: шлях до json файлу

        Raises:
            FileNotFoundError: якщо файл не знайдено
            json.JSONDecodeError: якщо json невалідний
            ValueError: якщо дані в json некоректні
        """
        # використовую допоміжний метод, щоб завантажити дані з файлу
        # Це дозволяє уникнути дублювання коду в load_customers та load_orders
        data = self._load_json_file(file_path)

        # спроба get в products, якщо немає повертаю порожній список[]
        # це захищає від помилки KeyError якщо в json немає ключа 'products'
        products_data = data.get('products', [])

        # встановлюю прапорець-лічильник успішно завантажених товарів
        loaded_count = 0

        # Перебираю кожен товар з json
        for product_data in products_data:
            try:
                # валідую та створюю товар
                # # _create_product_from_data викине помилку якщо дані невалідні
                product = self._create_product_from_data(product_data)

                # перевірка на дублікати id щоб вони точно були унікальними, хоча за правило вони і так унікальні
                if product.id in self.products:
                    print(
                        f"товар {product.id} вже існує, перезапис "

                    )

                # Зберігаємо товар у словнику з ключем = id товару
                # Тепер можна швидко знайти self.products["вказаний id"]
                self.products[product.id] = product
                loaded_count += 1

            except (ValueError, KeyError, InvalidOperation) as e:
                # Якщо заглючить на товарі то просто пропускаємо цей товар і йдемо далі
                print(
                    f"помилка при завантаженні товару "
                    f"{product_data.get('id', 'unknown')}: {e}"
                )
                continue # перехід до наступного товару

        print(f"завантажено {loaded_count} товарів з {len(products_data)}")

    def load_customers(self, file_path: str) -> None:
        """
        завантажує клієнтів з json файлу.

        Args:
            file_path: шлях до json файлу

        Raises:
            FileNotFoundError: якщо файл не знайдено
            json.JSONDecodeError: якщо json невалідний
            ValueError: якщо дані в json некоректні
        """
        data = self._load_json_file(file_path)
        customers_data = data.get('customers', [])
        loaded_count = 0

        for customer_data in customers_data:
            try:
                # Створюємо клієнта з даних json
                customer = self._create_customer_from_data(customer_data)

                # перевірка на дублікати
                if customer.customer_id in self.customers:
                    print(
                        f"попередження. клієнт {customer.customer_id} "
                        f"вже існує, перезапис"
                    )

                self.customers[customer.customer_id] = customer
                loaded_count += 1

            except (ValueError, KeyError) as e:
                print(
                    f"помилка при завантаженні клієнта "
                    f"{customer_data.get('customer_id', 'unknown')}: {e}"
                )
                continue

        print(f"завантажено {loaded_count} клієнтів з {len(customers_data)}")

    def load_orders(self, file_path: str) -> None:
        """
        завантажує історичні замовлення з json файлу

        Args:
            file_path: шлях до json файлу

        Raises:
            FileNotFoundError: якщо файл не знайдено
            json.JSONDecodeError: якщо json невалідний
        """
        data = self._load_json_file(file_path)
        orders_data = data.get('orders', [])
        loaded_count = 0

        for order_data in orders_data:
            try:
                # Отримуємо необхідні дані з json
                order_id = order_data['order_id']
                customer_id = order_data['customer_id']
                product_id = order_data['product_id']
                quantity = order_data['quantity']

                # перевірка чи існує клієнт з таким id
                # .get() поверне None, якщо ключа немає
                customer = self.customers.get(customer_id)
                if customer is None:
                    print(
                        f"клієнт {customer_id} не знайдений, "
                        f"пропускаємо замовлення {order_id}"
                    )
                    continue

                # перевірка на чи існує товар з таким id
                product = self.products.get(product_id)
                if product is None:
                    print(
                        f"товар {product_id} не знайдений, "
                        f"пропускаємо {order_id}"
                    )
                    continue

                # перевірка на дублікат замовлення
                if order_id in self.orders:
                    print(
                        f"Попередження: замовлення {order_id} вже існує, "
                        f"пропускаємо"
                    )
                    continue

                # створюємо замовлення
                order = Order(order_id=order_id)

                # так як це історичне замовлення, товар вже був проданий раніше
                # Тому додаємо товар без зміни складу
                self._add_product_to_order_without_stock_change(
                    order, product, quantity
                )

                # прив'язуємо замовлення до клієнта
                # метод add_order класу customer додасть нам замовлення до списку замовлень клієнта
                customer.add_order(order)

                # зберігаємо замовлення у словнику
                # тепер можна швидко знайти self.orders["тут id"]
                self.orders[order_id] = order
                loaded_count += 1

            except (ValueError, KeyError) as e:
                print(
                    f"помилка при завантаженні замовлення "
                    f"{order_data.get('order_id', 'unknown')}: {e}"
                )
                continue

        print(
            f"завантажено {loaded_count} замовлень з {len(orders_data)}"
        )

    def _load_json_file(self, file_path: str) -> dict:
        """
        допоміжний метод для завантаження json файла

        Args:
            file_path: шлях до файла

        Returns:
            dict: розпарсений json як словник python
            (значить, що беретьсяґ сирий рядок тексту json і
            перетворюється на dict, де до даних можна
            звертатися за ключами)
)

        Raises:
            FileNotFoundError: якщо файл не існує
            json.JSONDecodeError: якщо json невалідний
        """
        try:
            with open(file_path, 'r', encoding="utf-8") as file:
                # json.load() перетворює json текст у python словник
                data = json.load(file)
            return data

        except FileNotFoundError:
            # виводимо повідомлення та пробрасуємо помилку далі
            print(f"помилка. файл {file_path} не знайдено")
            raise  # пробрасуємо помилку вище

        except json.JSONDecodeError as e:
            # e.msg - текст помилки
            # e.lineno - номер рядка де помилка
            # e.colno - номер колонки де помилка
            print(
                f"помилка json у файлі {file_path}: "
                f"{e.msg} (рядок {e.lineno}, позиція {e.colno})"
            )
            raise

    def _create_product_from_data(self, product_data: dict) -> Product:
        """
        створює об'єкт Product з даних словника.

        робить валідацію даних перед створенням об'єкта.

        Args:
            product_data: словник з даними товару

        Returns:
            Product: новий об'єкт товару

        Raises:
            KeyError: якщо обов'язкове поле відсутнє
            ValueError: якщо дані невалідні
            InvalidOperation: якщо ціна не може бути перетворена в Decimal
        """
        # перевіряємо наявність всіх обов'язкових полів
        # якщо хоча б одного немає викинеться KeyError
        required_fields = ['id', 'name', 'category', 'price', 'quantity_in_stock']
        for field in required_fields:
            if field not in product_data:
                raise KeyError(f"відсутнє обов'язкове поле - {field}")

        # додаткова валідація перед створенням об'єкта
        try:
            # десімал може викинути InvalidOperation, якщо рядок невалідний
            price = Decimal(str(product_data['price']))
        except (InvalidOperation, ValueError) as e:
            raise ValueError(
                f"невалідна ціна '{product_data['price']}': {e}"
            )

        # перевіряємо, що кількість це ціле число
        quantity = product_data['quantity_in_stock']
        if not isinstance(quantity, int):
            raise ValueError(
                f"кількість має бути цілим числом"
            )

        # створюємо об'єкт Product
        # клас Product сам перевірить, що price > 0 та quantity >= 0
        # якщо там будуть невалідні значення виклик конструктора викине valueerror
        return Product(
            id=product_data['id'],
            name=product_data['name'],
            category=product_data['category'],
            price=price,
            quantity_in_stock=quantity
        )

    def _create_customer_from_data(self, customer_data: dict) -> Customer:
        """
        створює об'єкт Customer з даних словника.

        Args:
            customer_data: словник з даними клієнта

        Returns:
            Customer: новий об'єкт клієнта

        Raises:
            KeyError: якщо обов'язкове поле відсутнє
        """
        required_fields = ['customer_id', 'name', 'email']
        for field in required_fields:
            if field not in customer_data:
                raise KeyError(f"відсутнє обов'язкове поле - {field}")

        return Customer(
            customer_id=customer_data['customer_id'],
            name=customer_data['name'],
            email=customer_data['email']
        )

    def _add_product_to_order_without_stock_change(
        self,
        order: Order,
        product: Product,
        quantity: int
    ) -> None:
        """
        додає товар до замовлення без зміни складу

        використовується при завантаженні історичних замовлень,
        бо товар вже був проданий раніше і склад вже зменшений,
        тому нічого більше не потрібно зменшувати

        Args:
            order: замовлення, до якого додаємо товар
            product: товар для додавання
            quantity: кількість одиниць

        Raises:
            ValueError: якщо quantity <= 0
        """
        if quantity <= 0:
            raise ValueError("кількість має бути більше 0")

        # Перевіряємо чи вже є цей товар у замовленні
        # використовуємо той приватний метод _find_item класу order
        existing_item = order._find_item(product)

        if existing_item:
            # Якщо товар вже є то збільшуємо кількість
            existing_item.increase_quantity(quantity)
        else:
            # Якщо товару немає тоді створюємо нову позицію
            # OrderItem сам зафіксує ціну на момент замовлення
            order.items.append(OrderItem(product, quantity))

        # Перераховуємо загальну суму замовлення
        order.calculate_total()

    def get_product_by_id(self, product_id: str) -> Product | None:
        """
        знаходить товар за його id.

        Args:
            product_id: унікальний ідентифікатор товару

        Returns:
            Product | None: знайдений товар або None, якщо не знайдено
        """
        # .get() поверне None, якщо ключа немає у словнику
        return self.products.get(product_id)

    def get_customer_by_id(self, customer_id: str) -> Customer | None:
        """
        знайде клієнта за його id.

        Args:
            customer_id: унікальний ідентифікатор клієнта

        Returns:
            Customer | None: знайдений клієнт або None, якщо не знайдено
        """
        return self.customers.get(customer_id)

    def get_order_by_id(self, order_id: str) -> Order | None:
        """
        знаходить замовлення за його id.

        Args:
            order_id: унікальний ідентифікатор замовлення

        Returns:
            Order | None: знайдене замовлення або None, якщо не знайдено
        """
        return self.orders.get(order_id)



#############################################################################################
# Перевірка
#############################################################################################
#############################################################################################

    # базові класи
def comprehensive_t():
    # Product
    try:
        product = Product(
            id="te_1",
            name="якийсь товар",
            category="test",
            price=Decimal("100.52"),
            quantity_in_stock=10
        )
        print(f"товар: {product.name}, ціна: {product.price}")
        print(f"перевірка типу: {type(product.price).__name__}")

        # зміна ціни
        product.change_price(Decimal("120.75"))
        print(f"ціна {product.price}")
        print(f"перевірка типу: {type(product.price).__name__}")

        # зміна кількості
        product.change_quantity_in_stock(15)
        print(f"кількість {product.quantity_in_stock}")

        # зменшення запасу
        product.decrease_stock(5)
        print(f"залишилось {product.quantity_in_stock}")

    except ValueError as e:
        print(f"помилка {e}")

    # замовлення
    # робимо декілька товарів
    product1 = Product("pr1", "якась іграшка", "іграшки", Decimal("250.12"), 20)
    product2 = Product("pr2", "констру", "конструктори", Decimal("500.13"), 10)

    # Створюємо замовлення
    order = Order("order_1")

    try:
        order.add_product(product1, 2)
        order.add_product(product2, 1)

        print(f"id створен.замовлення: {order.order_id}")
        print(f"скільки товарів: {len(order.items)}")
        print(f"сума: {order.total_sum}")
        print(f"перевірка типу: {type(order.total_sum).__name__}")
        print(f"залишок товару 1: {product1.quantity_in_stock}")
        print(f"залишок товару 2: {product2.quantity_in_stock}")

        # додати кількість товару. перегнути
        try:
            order.add_product(product1, 100)
        except ValueError as e:
            print(f"очікувано стільки не має {e}")

    except Exception as e:
        print(f"помилка {e}")

    # клієнти
    customer = Customer("cust_test", "Cirilla", "the_Lion_cub_from_Tsintra@example.com")
    customer.add_order(order)

    print(f"клієнт: {customer.name}")
    print(f"мило: {customer.email}")
    print(f"кількість замовлень: {len(customer.orders)}")
    print(f"сума останнього: {customer.orders[0].total_sum}")
    print(f"перевірка типу: {type(customer.orders[0].total_sum).__name__}")

    # менеджер
    manager = ToyShopManager()

    # дані без файлів
    manager.products["t_prod"] = product1
    manager.customers["t_cust"] = customer
    manager.orders["t_order"] = order

    # пошук
    found_product = manager.get_product_by_id("t_prod")
    found_customer = manager.get_customer_by_id("t_cust")
    found_order = manager.get_order_by_id("t_order")

    print(f"пош.товар: {'успішно' if found_product else 'неуспішно'}")
    print(f"пош.клієнт: {'успішно' if found_customer else 'неуспішно'}")
    print(f"пошук замовлення: {'успішно' if found_order else 'неуспішно'}")

    # пошук неіснуючого
    not_found = manager.get_product_by_id("не_існує")
    print(f"✓ Пошук неіснуючого: {'не знайдено (нормально)' if not_found is None else 'ненормально'}")

    # перевірка додавання того ж товару двічі
    double_product = Product("dbl", "дабл", "щось", Decimal("100.13"), 50)
    double_order = Order("double_order")

    double_order.add_product(double_product, 5)
    print(f"перше додавання {len(double_order.items)}, сума {double_order.total_sum}")
    print(f"перевірка типу: {type(double_order.total_sum).__name__}")

    # додаємо ще раз
    double_order.add_product(double_product, 3)
    print(f"друге додавання {len(double_order.items)}, сума: {double_order.total_sum}")
    print(f"перевірка типу: {type(double_order.total_sum).__name__}")
    print(f"кількість у позиції {double_order.items[0].quantity}")
    print(f"потрібно 8 (5+3) {'так' if double_order.items[0].quantity == 8 else 'ні'}")

    # критичний сцен.
    # Невалідна ціна
    try:
        Product("bad", "щось", "щось", Decimal("-100"), 10)
        print("від'ємна ціна")
    except ValueError as e:
        print(f"очікувана відмова {e}")

    # невалідна кількість
    try:
        Product("bad2", "щось", "щось", Decimal("100"), -5)
        print("відє'мна кількість")
    except ValueError as e:
        print(f"очікувана відмова {e}")

    # пусте замовлення
    empty_order = Order("empty_order")
    print(f"пусте замовлення, сума: {empty_order.calculate_total()}")

    # перевірка на точність
    precise_product = Product(
        id="precise",
        name="якийсь товар",
        category="щось",
        price=Decimal("99.99"),
        quantity_in_stock=3
    )

    precise_order = Order("precise_order")
    precise_order.add_product(precise_product, 3)

    expected_total = Decimal("99.99") * 3
    actual_total = precise_order.total_sum

    print(f"одиниці: {precise_product.price}")
    print(f"кількість 3")
    print(f"очікувана сума: {expected_total}")
    print(f"перевірка типу: {type(expected_total).__name__}")
    print(f"фактична сума: {actual_total}")
    print(f"перевірка типу: {type(actual_total).__name__}")
    print(f"перевірка {'так' if expected_total == actual_total else 'ні'}")

    #історії замовлень
    # Змінюємо ціну товару
    old_price = precise_product.price
    precise_product.change_price(Decimal("120.12"))

    # нове замовлення з новою ціною
    new_order = Order("new_order")
    new_order.add_product(precise_product, 1)

    print(f"стара ціна товару {old_price}")
    print(f"перевірка типу: {type(old_price).__name__}")
    print(f"нова ціна товару {precise_product.price}")
    print(f"перевірка типу: {type(precise_product.price).__name__}")
    print(f"ціна у старому замовленні {precise_order.items[0].price_at_order}")
    print(f"перевірка типу: {type(precise_order.items[0].price_at_order).__name__}")
    print(f"ціна у новому замовленні {new_order.items[0].price_at_order}")
    print(f"перевірка типу: {type(new_order.items[0].price_at_order).__name__}")
    print(
        f"ціни різні у різних замовленнях {'так' if precise_order.items[0].price_at_order != new_order.items[0].price_at_order else 'ні'}")

######################################################################
######################################################################
######################################################################

def create_t_json():
    # products.json
    products_data = {
        "products": [
            {
                "id": "prod_1",
                "name": "Totoro",
                "category": "toy",
                "price": "3680.45",
                "quantity_in_stock": 10
            },
            {
                "id": "prod_2",
                "name": "Lego Star Wars",
                "category": "construction set",
                "price": "3359.34",
                "quantity_in_stock": 8
            },
            {
                "id": "prod_3",
                "name": "Wooden Puzzle",
                "category": "toy",
                "price": "279.15",
                "quantity_in_stock": 15
            }
        ]
    }

    # customers.json
    customers_data = {
        "customers": [
            {
                "customer_id": "cust_1",
                "name": "Yennefer",
                "email": "yennefer_of_vengerberg@example.com"
            },
            {
                "customer_id": "cust_2",
                "name": "Geralt",
                "email": "geralt_of_rivia@example.com"
            }
        ]
    }

    # orders.json (історичні)
    orders_data = {
        "orders": [
            {
                "order_id": "order_1",
                "customer_id": "cust_1",
                "product_id": "prod_1",
                "quantity": 2
            }
        ]
    }

    # запис
    try:
        with open("products.json", "w", encoding="utf-8") as f:
            json.dump(products_data, f, indent=2, ensure_ascii=False)

        with open("customers.json", "w", encoding="utf-8") as f:
            json.dump(customers_data, f, indent=2, ensure_ascii=False)

        with open("orders.json", "w", encoding="utf-8") as f:
            json.dump(orders_data, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"помилка.не створеном json {e}")


def t_full_workflow():
    # створення файла
    create_t_json()

    # створ.менеджер і завантажуємо дані
    manager = ToyShopManager()
    try:
        manager.load_products("products.json")
        manager.load_customers("customers.json")
        manager.load_orders("orders.json")
    except Exception as e:
        print(f"помилка.не завантажилось{e}")
        return

    # перевірка завантаження
    print(f"\nсписок товарів ({len(manager.products)}):")
    for product_id, product in manager.products.items():
        print(f"{product.name}")
        print(f"id: {product_id}")
        print(f"категорія: {product.category}")
        print(f"ціна: {product.price}")
        print(f"на складі: {product.quantity_in_stock}")
        print()

    print(f"клієнти ({len(manager.customers)}):")
    for customer_id, customer in manager.customers.items():
        print(f"{customer.name} ({customer.email})")
        print(f"id: {customer_id}")
        print(f"історія замовлень: {len(customer.orders)}")
        print()

    print(f"історичні замовлення ({len(manager.orders)}):")
    for order_id, order in manager.orders.items():
        print(f"замовлення {order_id}")
        print(f"товарів: {len(order.items)}")
        print(f"сума: {order.total_sum}")
        for item in order.items:
            print(f"- {item.product.name}: {item.quantity} × {item.price_at_order} = {item.get_subtotal()}")
        print()

    # + нове замовлення
    # знаходимо клієнта та товар
    customer = manager.get_customer_by_id("cust_1")
    product = manager.get_product_by_id("prod_3")

    if customer and product:
        print(f"клієнт: {customer.name}")
        print(f"товар: {product.name}")
        print(f"ціна: {product.price}")
        print(f"на складі до замовлення: {product.quantity_in_stock}")

        # створюємо нове замовлення
        new_order = Order(order_id="order_3")

        try:
            new_order.add_product(product, 3)
            customer.add_order(new_order)
            manager.orders[new_order.order_id] = new_order

            print(f"\n замовлення створено")
            print(f"склад після замовлення: {product.quantity_in_stock}")
            print(f"сума замовлення: {new_order.total_sum}")
            print(f"перевірка типу: {type(new_order.total_sum).__name__}")
            print(f"всього замовлень у клієнта: {len(customer.orders)}")

        except ValueError as e:
            print(f"помилка при створенні замовлення: {e}")

    # зміна ціни товару
    product_to_change = manager.get_product_by_id("prod_1")
    if product_to_change:
        old_price = product_to_change.price
        new_price = Decimal("3999.16")

        print(f"товар: {product_to_change.name}")
        print(f"стара ціна: {old_price}")
        print(f"перевірка типу, стара ціна: {type(old_price).__name__}")


        product_to_change.change_price(new_price)

        print(f"нова ціна: {product_to_change.price}")
        print(f"різниця: {new_price - old_price}")
        print(f"перевірка типу, нова ціна: {type(product_to_change.price).__name__}")

        # перевіряємо що історичні замовлення не змінились
        historical_order = manager.get_order_by_id("order_1")
        if historical_order:
            for item in historical_order.items:
                if item.product.id == "prod_1":
                    print(f"\nціна в історичному замовленні")
                    print(f"{item.price_at_order} ")

#############################################################################################
#############################################################################################
#############################################################################################

if __name__ == "__main__":
    comprehensive_t()
    t_full_workflow()

