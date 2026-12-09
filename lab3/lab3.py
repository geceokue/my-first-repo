#Singleton
class SmartHomeHub:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.devices = {}
        return cls._instance

    def add(self, device):
        self.devices[device] = "выключен"

    def turn_on(self, device):
        self.devices[device] = "включен"

    def show(self):
        print("Умный дом:", self.devices)

mom = SmartHomeHub()
mom.add("свет")
mom.turn_on("свет")

son = SmartHomeHub()
son.add("кондиционер")

print(mom is son)
print(son.devices)
print(mom.devices)

#Factory Method
class Coffee:
    name = ""

    def serve(self):
        print(f"Подаём {self.name}")

class Latte(Coffee):
    name = "латте"

class Espresso(Coffee):
    name = "эспрессо"

class Barista:
    def make_coffee(self):
        pass

    def serve_coffee(self):
        coffee = self.make_coffee()
        coffee.serve()

class LatteBarista(Barista):
    def make_coffee(self):
        return Latte()

class EspressoBarista(Barista):
    def make_coffee(self):
        return Espresso()

LatteBarista().serve_coffee()
EspressoBarista().serve_coffee()

#Abstract Factory
class Button:
    def paint(self):
        pass

class DarkButton(Button):
    def paint(self):
        print("Тёмная кнопка")

class LightButton(Button):
    def paint(self):
        print("Светлая кнопка")

class Input:
    def paint(self):
        pass

class DarkInput(Input):
    def paint(self):
        print("Тёмное поле ввода")

class LightInput(Input):
    def paint(self):
        print("Светлое поле ввода")

class ThemeFactory:
    def create_button(self):
        pass

    def create_input(self):
        pass

class DarkFactory(ThemeFactory):
    def create_button(self):
        return DarkButton()

    def create_input(self):
        return DarkInput()

class LightFactory(ThemeFactory):
    def create_button(self):
        return LightButton()

    def create_input(self):
        return LightInput()

def render(factory):
    factory.create_button().paint()
    factory.create_input().paint()

render(DarkFactory())
render(LightFactory())

#Builder

class Order:
    def __init__(self):
        self.parts = []

    def add(self, part):
        self.parts.append(part)

    def __str__(self):
        return "Заказ: " + ", ".join(self.parts)

class OrderBuilder:
    def __init__(self):
        self.order = Order()

    def add_product(self):
        self.order.add("товар «Книга по Формуле-1»")

    def add_delivery(self):
        self.order.add("доставка курьером")

    def add_payment(self):
        self.order.add("оплата картой")

    def add_gift_wrap(self):
        self.order.add("подарочная упаковка")

    def get_result(self):
        return self.order

class Director:
    def __init__(self, builder):
        self.builder = builder

    def build_simple_order(self):
        self.builder.add_product()
        self.builder.add_delivery()
        self.builder.add_payment()

    def build_gift_order(self):
        self.builder.add_product()
        self.builder.add_delivery()
        self.builder.add_payment()
        self.builder.add_gift_wrap()

builder = OrderBuilder()
director = Director(builder)

director.build_gift_order()
order = builder.get_result()

print(order)
