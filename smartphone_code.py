class Smartphones:
    def __init__(self, model, price):
        self.smartphone_model = model
        self.price = price

    def IsCheap(self):
        if self.price < 300:
            return True
        else:
            return False
