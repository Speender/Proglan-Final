from flask import Blueprint, jsonify, request
from services.service import OrderService

# Define Blueprint
order_bp = Blueprint('order_bp', __name__)
service = OrderService()

@order_bp.route('/orders', methods=['GET'])
def get_orders():
    orders = service.get_all_orders()
    return jsonify({"success": True, "data": orders, "message": "Orders retrieved successfully"})

@order_bp.route('/add-order', methods=['POST'])
def add_order():
    try:
        new_order = service.create_order(request.json)
        return jsonify({"success": True, "data": new_order, "message": f"Successfully added {new_order['orderName']}!"})
    except Exception:
        return jsonify({"success": False, "message": "Failed to add order."}), 400

@order_bp.route('/update/<int:order_id>', methods=['PUT'])
def update_order(order_id):
    success = service.update_order(order_id, request.json)
    if success:
        return jsonify({"success": True, "message": "Order updated successfully!"})
    return jsonify({"success": False, "message": "Order not found."}), 404

@order_bp.route('/delete/<int:order_id>', methods=['DELETE'])
def delete_order(order_id):
    success = service.delete_order(order_id)
    if success:
        return jsonify({"success": True, "message": "Order deleted successfully."})
    return jsonify({"success": False, "message": "Order not found."}), 404

@order_bp.route('/total-bill', methods=['GET'])
def get_total_bill():
    totals = service.calculate_bill()
    return jsonify({"success": True, "data": totals})