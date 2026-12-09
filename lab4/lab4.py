#Strategy
class PaymentStrategy:
    def pay(self, amount):
        pass
      
class CardPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Оплата картой на сумму {amount} руб. прошла успешно"

class CashPayment(PaymentStrategy):
    def pay(self, amount):
        return f"Оплата наличными на сумму {amount} руб. принята"

class Order:
    def __init__(self, strategy):
        self.strategy = strategy

    def process_payment(self, amount):
        print(self.strategy.pay(amount))

order1 = Order(CardPayment())
order1.process_payment(1500)

order2 = Order(CashPayment())
order2.process_payment(800)

order2.strategy = CardPayment()
order2.process_payment(1200)

#Chain of Responsibility
class Handler:
    def __init__(self, kind, name, next_=None):
        self.kind = kind
        self.name = name
        self.next = next_

    def handle(self, request):
        if request == self.kind:
            return f"Обработано: {self.name}"
        if self.next is not None:
            return self.next.handle(request)
        return "Не найдено"

support = Handler("support", "Служба поддержки")
delivery = Handler("delivery", "Служба доставки", support)
refund = Handler("refund", "Отдел возвратов", delivery)

print(refund.handle("refund"))   
print(refund.handle("delivery"))  
print(refund.handle("support"))   
print(refund.handle("other")) 

#Iterator
class PlaylistIterator:
    def __init__(self, tracks):
        self.tracks = tuple(tracks)
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.tracks):
            raise StopIteration
        track = self.tracks[self.index]
        self.index += 1
        return track

class Playlist:
    def __init__(self, tracks):
        self.tracks = tuple(tracks)

    def __iter__(self):
        return PlaylistIterator(self.tracks)

playlist = Playlist(["Track 1", "Track 2", "Track 3"])

for track in playlist:
    print(track)

print(list(playlist)) 
print(list(playlist))
