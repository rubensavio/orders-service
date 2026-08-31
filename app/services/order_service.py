from app.models.order import Order
from app.db import db


def createOrder(order: Order) -> Order:
    # persist the new order
    db.orders.insert(order)
    return order


def cancelOrder(order: Order) -> Order:
    # remove a previously placed order
    db.orders.remove(order)
    return order
