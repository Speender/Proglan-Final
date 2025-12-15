from db import get_db_connection
from models import Order

class OrderRepository:
    def get_all(self):
        conn = get_db_connection()
        rows = conn.execute('SELECT * FROM orders').fetchall()
        conn.close()
        # Convert DB rows to Order objects
        return [Order(row['id'], row['orderName'], row['price'], row['discounted']) for row in rows]

    def add(self, order_name, price, discounted):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO orders (orderName, price, discounted) VALUES (?, ?, ?)',
            (order_name, price, int(discounted))
        )
        conn.commit()
        new_id = cursor.lastrowid
        conn.close()
        return new_id

    def find_by_id(self, order_id):
        conn = get_db_connection()
        row = conn.execute('SELECT * FROM orders WHERE id = ?', (order_id,)).fetchone()
        conn.close()
        if row:
            return Order(row['id'], row['orderName'], row['price'], row['discounted'])
        return None

    def update(self, order_id, name, price, discounted):
        conn = get_db_connection()
        conn.execute('''
            UPDATE orders 
            SET orderName = ?, price = ?, discounted = ?
            WHERE id = ?
        ''', (name, price, int(discounted), order_id))
        conn.commit()
        conn.close()

    def delete(self, order_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM orders WHERE id = ?', (order_id,))
        conn.commit()
        conn.close()
        return cursor.rowcount > 0