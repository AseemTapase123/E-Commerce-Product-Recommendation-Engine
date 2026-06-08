"""
Core Recommendation Engine implementing native Heap-Based sorting and HashMap storage.
"""
import heapq
from src.models import Product, User

class RecommendationEngine:
    def __init__(self):
        self.product_map = {}  # HashMap storage: Key = Product_ID -> Value = Product Object
        self.user_map = {}     # HashMap storage: Key = User_ID    -> Value = User Object

    def register_product(self, product: Product):
        self.product_map[product.product_id] = product

    def register_user(self, user: User):
        self.user_map[user.user_id] = user

    def calculate_match_score(self, user: User, product: Product) -> float:
        """
        Algorithmic heuristic combining product quality and user interactions.
        """
        score = product.base_rating  # Baseline anchor score
        
        # 1. Category Matching Weight (Cart Recency Affinity)
        for cart_item_id in user.cart_items:
            cart_item = self.product_map.get(cart_item_id)
            if cart_item and cart_item.category == product.category:
                score += 5.0
                break  # Award category weight once

        # 2. Search Intent Matching Weight (Jaccard-like tag match against queries)
        for query in user.search_history:
            # Check if search terms show up in product title or descriptive tags
            if query in product.title.lower() or any(query in tag for tag in product.tags):
                score += 3.0

        return round(score, 2)

    def get_personalized_recommendations(self, user_id: str, top_n: int = 3) -> list:
        """
        Generates top N recommended items using a Max-Heap to achieve optimal O(N log K) time.
        """
        user = self.user_map.get(user_id)
        if not user:
            return []

        heap = []
        
        for p_id, product in self.product_map.items():
            # Filtering Layer: Instantly drop items the user has already bought
            if p_id in user.purchase_history:
                continue
            
            score = self.calculate_match_score(user, product)
            
            # Python heap modules default to a Min-Heap layout.
            # Invert the score value to negative to achieve Max-Heap behavior.
            heapq.heappush(heap, (-score, p_id))

        # Build output results list by pulling items out of the heap
        recommendations = []
        count = min(top_n, len(heap))
        for _ in range(count):
            neg_score, p_id = heapq.heappop(heap)
            recommendations.append((self.product_map[p_id], -neg_score))
            
        return recommendations

    def get_similar_products(self, target_product_id: str, top_n: int = 3) -> list:
        """
        Content-Based Filtering: Identifies closely related items via Jaccard tag similarities.
        """
        target_prod = self.product_map.get(target_product_id)
        if not target_prod:
            return []

        heap = []
        for p_id, product in self.product_map.items():
            if p_id == target_product_id:
                continue

            # Calculate the intersection and union of tags across sets
            intersection = target_prod.tags.intersection(product.tags)
            union = target_prod.tags.union(product.tags)
            
            jaccard_score = len(intersection) / len(union) if union else 0.0
            
            # Boost score if items share the exact same top-level category
            if target_prod.category == product.category:
                jaccard_score += 0.5

            heapq.heappush(heap, (-jaccard_score, p_id))

        similar_items = []
        count = min(top_n, len(heap))
        for _ in range(count):
            neg_jaccard, p_id = heapq.heappop(heap)
            similar_items.append((self.product_map[p_id], round(-neg_jaccard, 2)))

        return similar_items