from app.sample_data import SAMPLE_ORDERS
from app.services.order_service import cancelOrder, createOrder

if __name__ == "__main__":
    for order in SAMPLE_ORDERS:
        print(f"\n  createOrder({order.orderId}) — {order.customerName}, amount {order.amount}")
        createOrder(order)
        print(f"  created order {order.orderId}")

    # The last order is then cancelled, so both business events fire.
    doomed = SAMPLE_ORDERS[-1]
    print(f"\n  cancelOrder({doomed.orderId}) — {doomed.customerName}")
    cancelOrder(doomed)
    print(f"  cancelled order {doomed.orderId}")
    print("")
