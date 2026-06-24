class OrderService:
    def __init__(self, event_bus):
        self.event_bus = event_bus

    def create_order(self, order):
        print(f"\nOrder {order['id']} created")

        self.event_bus.emit(
            "order.created",
            order
        )

    def pay_order(self, order):
        print(f"\nOrder {order['id']} paid")

        self.event_bus.emit(
            "order.paid",
            order
        )