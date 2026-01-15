# 1.py

import heapq
from collections import defaultdict

class Almirah:
    def __init__(self, shelves):
        self.shelves = shelves
        self.storage = defaultdict(list)

    def arrange(self, clothes):
        """
        clothes: list of tuples (category, frequency, item_name)
        """
        # Max-heap based on frequency
        heap = []
        for category, freq, item in clothes:
            heapq.heappush(heap, (-freq, category, item))

        shelf_map = {i: [] for i in range(1, self.shelves + 1)}
        shelf_index = 1

        while heap:
            freq, category, item = heapq.heappop(heap)
            shelf_map[shelf_index].append((category, item))
            shelf_index += 1
            if shelf_index > self.shelves:
                shelf_index = 1

        self.storage = shelf_map
        return shelf_map


if __name__ == "__main__":
    almirah = Almirah(4)

    clothes = [
        ("Casual", 10, "T-Shirt"),
        ("Casual", 9, "Jeans"),
        ("Formal", 8, "Shirt"),
        ("Formal", 7, "Blazer"),
        ("Traditional", 4, "Kurta"),
        ("Party", 2, "Jacket"),
    ]

    arrangement = almirah.arrange(clothes)

    for shelf, items in arrangement.items():
        print(f"Shelf {shelf}: {items}")
