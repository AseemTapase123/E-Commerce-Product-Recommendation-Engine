"""
Models module defining core entity abstractions for Products and Users.
"""

class Product:
    def __init__(self, product_id: str, title: str, category: str, tags: list, base_rating: float):
        self.product_id = product_id
        self.title = title
        self.category = category
        self.tags = set(tag.lower() for tag in tags)
        self.base_rating = base_rating

    def __repr__(self):
        return f"[Product {self.product_id}] {self.title} ({self.category}) - ★{self.base_rating}"


class User:
    def __init__(self, user_id: str, username: str):
        self.user_id = user_id
        self.username = username
        self.search_history = []       # Ordered list of search query string phrases
        self.cart_items = []           # Ordered list of Product IDs currently in cart
        self.purchase_history = set()   # Unordered Hash Set of already purchased Product IDs for O(1) checks

    def add_search(self, query: str):
        self.search_history.append(query.lower())

    def add_to_cart(self, product_id: str):
        if product_id not in self.cart_items:
            self.cart_items.append(product_id)

    def complete_purchase(self, product_id: str):
        self.purchase_history.add(product_id)
        # Clean up cart upon purchase confirmation
        if product_id in self.cart_items:
            self.cart_items.remove(product_id)

    def __repr__(self):
        return f"[User {self.user_id}] {self.username} | Purchases: {len(self.purchase_history)} items"