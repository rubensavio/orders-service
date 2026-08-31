from dataclasses import dataclass


@dataclass
class Order:
    orderId: str
    customerId: str
    customerName: str
    email: str
    amount: float
