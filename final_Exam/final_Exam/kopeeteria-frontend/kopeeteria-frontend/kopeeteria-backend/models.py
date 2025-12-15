class Order:
    def __init__(self, id, order_name, price, discounted):
        self.id = id
        self.order_name = order_name
        self.price = price
        self.discounted = bool(discounted)

    def to_dict(self):
        return {
            "id": self.id,
            "orderName": self.order_name,
            "price": self.price,
            "discounted": self.discounted
        }