from repositories.repository import OrderRepository

class OrderService:
    def __init__(self):
        self.repo = OrderRepository()

    def get_all_orders(self):
        orders = self.repo.get_all()
        # Convert list of objects to list of dicts for JSON
        return [order.to_dict() for order in orders]

    def create_order(self, data):
        new_id = self.repo.add(data['orderName'], float(data['price']), data['discounted'])
        return {
            "id": new_id,
            "orderName": data['orderName'],
            "price": float(data['price']),
            "discounted": data['discounted']
        }

    def update_order(self, order_id, data):
        existing_order = self.repo.find_by_id(order_id)
        if not existing_order:
            return False

        # Use new data if provided, otherwise keep old data (logic handled here)
        new_name = data.get('orderName', existing_order.order_name)
        new_price = float(data.get('price', existing_order.price))
        new_discount = data.get('discounted', existing_order.discounted)

        self.repo.update(order_id, new_name, new_price, new_discount)
        return True

    def delete_order(self, order_id):
        return self.repo.delete(order_id)

    def calculate_bill(self):
        orders = self.repo.get_all()
        regular_total = 0
        discounted_total = 0

        for order in orders:
            regular_total += order.price
            if order.discounted:
                discounted_total += order.price * 0.95
            else:
                discounted_total += order.price
        
        return {
            "regularBillTotal": regular_total,
            "discountedBillTotal": discounted_total
        }