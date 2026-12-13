# the classes of the campus cafe order desk

CATEGORIES = ("coffee", "tea", "food")

class MenuItem:
    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    def can_sell(self, quantity):
        return 1 <= quantity <= self.stock

    def sell(self, quantity):
        if self.can_sell(quantity):
            self.stock -= quantity
            return True
        return False

    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    def __str__(self):
        return f"{self.code:<4} {self.name:<14} {self.category:<8} {self.price:>6.2f} TRY   stock: {self.stock}"

class Order:
    def __init__(self,order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.lines = []

    def add(self, item, quantity):
        if item.sell(quantity):
            line_total = item.price * quantity
            self.lines.append((item.code, item.name, quantity, line_total))
            return True
        return False

    def subtotal(self):
        return sum(line[3] for line in self.lines)

    def discount(self):
        sub = self.subtotal()
        if sub >= 300:
            return sub * 0.10
        return 0.0

    def total(self):
        return self.subtotal() - self.discount()

    def to_line(self):
        items_str = ",".join(f"{code}:{qty}" for code, _, qty, _ in self.lines)
        return f"{self.order_id}|{self.customer}|{items_str}|{self.total():.2f}"

    def receipt(self):
        text = [f"--- Order {self.order_id}: {self.customer} ---"]
        for _, name, qty, line_total in self.lines:
            left = f"{qty} x {name}"
            text.append(f"{left:<20} {line_total:>6.2f} TRY")
        text.append(f"Subtotal: {self.subtotal():.2f} TRY")
        text.append(f"Discount: {self.discount():.2f} TRY")
        text.append(f"Total: {self.total():.2f} TRY")
        return "\n".join(text)