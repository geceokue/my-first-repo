from abc import ABC, abstractmethod
from decimal import Decimal

#proxy
class OrderService(ABC):
    @abstractmethod
    def get_order(self, order_id):
        pass

class RealOrderService(OrderService):
    def __init__(self):
        self.orders = {
            1: {"owner": "Anna", "product": "Ноутбук"},
            2: {"owner": "Maria", "product": "Телефон"}
        }

    def get_order(self, order_id):
        return self.orders.get(order_id)


class OrderProxy(OrderService):
    def __init__(self, service, username, is_admin=False):
        self.service = service
        self.username = username
        self.is_admin = is_admin

    def get_order(self, order_id):
        order = self.service.get_order(order_id)

        if order is None:
            return None

        if self.is_admin or order["owner"] == self.username:
            return order

        raise PermissionError("Доступ запрещён")

service = RealOrderService()
user = OrderProxy(service, "Anna")
admin = OrderProxy(service, "Admin", True)

print(user.get_order(1))

try:
    print(user.get_order(2))
except PermissionError as error:
    print(error)

print(admin.get_order(2))
 
#adapter
class Payment(ABC):
    @abstractmethod
    def pay(self, rubles):
        pass

class ExternalPaymentSystem:
    def charge(self, kopecks):
        return f"Оплата: {kopecks} копеек"
      
class PaymentAdapter(Payment):
    def __init__(self, system):
        self.system = system

    def pay(self, rubles):
        amount = Decimal(str(rubles)) * 100

        if not amount.is_finite() or amount <= 0 or amount != int(amount):
            raise ValueError("Некорректная сумма")

        return self.system.charge(int(amount))

payment = PaymentAdapter(ExternalPaymentSystem())

print(payment.pay(1250.50))

#bridge
class DeliveryChannel(ABC):
    @abstractmethod
    def send(self, message):
        pass


class EmailChannel(DeliveryChannel):
    def send(self, message):
        return f"Email: {message}"


class SMSChannel(DeliveryChannel):
    def send(self, message):
        return f"SMS: {message}"

class Notification(ABC):
    def __init__(self, channel):
        self.channel = channel

    @abstractmethod
    def notify(self, order_id):
        pass

class OrderCreated(Notification):
    def notify(self, order_id):
        return self.channel.send(f"Заказ №{order_id} оформлен")


class OrderShipped(Notification):
    def notify(self, order_id):
        return self.channel.send(f"Заказ №{order_id} отправлен")


email = EmailChannel()
sms = SMSChannel()

print(OrderCreated(email).notify(1))
print(OrderCreated(sms).notify(1))
print(OrderShipped(email).notify(1))
print(OrderShipped(sms).notify(1))
