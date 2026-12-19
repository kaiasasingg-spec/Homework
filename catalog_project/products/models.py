PRODUCTS = [
    {'id': 1, 'name': 'Ноутбук Lenovo IdeaPad', 'price': 24999, 'category': 'Ноутбуки', 'quantity': 12, 'description': 'Ноутбук 15.6 дюйма, 16 ГБ ОЗП, SSD 512 ГБ.'},
    {'id': 2, 'name': 'Смартфон Samsung Galaxy A54', 'price': 15499, 'category': 'Смартфони', 'quantity': 4, 'description': 'Екран 6.4 дюйма, камера 50 МП.'},
    {'id': 3, 'name': 'Навушники Sony WH-1000XM4', 'price': 9999, 'category': 'Аудіо', 'quantity': 0, 'description': 'Бездротові з шумозаглушенням.'},
    {'id': 4, 'name': 'Миша Logitech MX Master 3', 'price': 3299, 'category': 'Аксесуари', 'quantity': 25, 'description': 'Ергономічна бездротова миша.'},
    {'id': 5, 'name': 'Клавіатура Keychron K2', 'price': 3799, 'category': 'Аксесуари', 'quantity': 5, 'description': 'Механічна бездротова клавіатура.'},
    {'id': 6, 'name': 'Монітор Dell U2723QE', 'price': 21999, 'category': 'Монітори', 'quantity': 0, 'description': '27 дюймів, 4K, IPS, USB-C.'},
    {'id': 7, 'name': 'Планшет Apple iPad 10', 'price': 17999, 'category': 'Планшети', 'quantity': 8, 'description': 'Екран 10.9 дюйма, 64 ГБ.'},
    {'id': 8, 'name': 'Веб-камера Logitech C920', 'price': 2499, 'category': 'Аксесуари', 'quantity': 1, 'description': 'Full HD з мікрофоном.'},
]


def get_all():
    return PRODUCTS


def get_available():
    return [p for p in PRODUCTS if p['quantity'] > 0]
