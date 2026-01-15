# 2.py

from collections import deque

class Luggage:
    def __init__(self, capacity):
        self.capacity = capacity
        self.bottom = deque()
        self.middle = deque()
        self.top = deque()
        self.access = deque()

    def pack(self, items):
        """
        items: list of tuples (item_name, weight, type)
        type: heavy, light, delicate, essential
        """
        for name, weight, item_type in items:
            if item_type == "heavy":
                self.bottom.appendleft((name, weight))
            elif item_type == "light":
                self.middle.append((name, weight))
            elif item_type == "delicate":
                self.top.append((name, weight))
            elif item_type == "essential":
                self.access.append((name, weight))

    def get_packing_order(self):
        return {
            "Bottom": list(self.bottom),
            "Middle": list(self.middle),
            "Top": list(self.top),
            "Side Pocket": list(self.access)
        }


if __name__ == "__main__":
    bag = Luggage(capacity=25)

    items = [
        ("Shoes", 5, "heavy"),
        ("Jeans", 4, "heavy"),
        ("Jacket", 3, "heavy"),
        ("T-Shirts", 2, "light"),
        ("Shorts", 1, "light"),
        ("Dress Shirt", 1, "delicate"),
        ("Blazer", 2, "delicate"),
        ("Toiletries", 1, "essential"),
        ("Socks", 1, "essential")
    ]

    bag.pack(items)
    packing = bag.get_packing_order()

    for section, content in packing.items():
        print(section, ":", content)
