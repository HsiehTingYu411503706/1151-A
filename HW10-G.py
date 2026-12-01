class Item:

    def __init__(self, name, price):
        self.name = name
        self.price = int(price)


class ShoppingCart:

    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def remove_item(self, item_name):
        for i, item in enumerate(self.items):
            if item.name == item_name:
                self.items.pop(i)
                break

    def get_total(self):
        return sum(item.price for item in self.items)


def main():
    cart = ShoppingCart()
    n = int(input().strip())

    for _ in range(n):
        parts = input().split()
        cmd = parts[0]

        if cmd == "add":
            item = Item(parts[1], int(parts[2]))
            cart.add_item(item)
        elif cmd == "remove":
            cart.remove_item(parts[1])
        elif cmd == "total":
            print(f"Total: {cart.get_total()}")


if __name__ == "__main__":
    main()
