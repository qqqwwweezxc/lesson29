class NotificationService:
    def __init__(self, event_bus):
        self.event_bus = event_bus

    def create_order(self, order):
        print(f"\nOrder {order['id']}. Email sent.")

    def pay_order(self, order):
        print(f"\nOrder {order['id']} paid. SMS sent.")