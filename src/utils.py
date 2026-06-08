"""
Helper module handling synthetic data generation and system file export operations.
"""
import os
from src.models import Product, User

def generate_synthetic_catalog(engine):
    """Populates the engine instance with mock e-commerce products."""
    products = [
        Product("P101", "Ultra Wireless ANC Headphones", "Electronics", ["audio", "wireless", "music", "gadgets"], 4.5),
        Product("P102", "Mechanical Ergonomic Keyboard", "Electronics", ["typing", "gaming", "office", "wired"], 4.2),
        Product("P103", "Ergonomic Office Smart Chair", "Furniture", ["chair", "office", "comfort", "home"], 4.7),
        Product("P104", "Pro Hydro-Weave Running Shoes", "Fitness", ["shoes", "running", "sports", "gear"], 4.1),
        Product("P105", "Stainless Steel Insulated Flask", "Fitness", ["water", "gym", "bottle", "accessories"], 4.4),
        Product("P106", "4K Ultra-HD Streaming Webcam", "Electronics", ["video", "camera", "streaming", "work"], 3.9),
        Product("P107", "Natural Bamboo Standing Desk", "Furniture", ["desk", "office", "wood", "home"], 4.8),
        Product("P108", "Cross-Training Leather Gym Gloves", "Fitness", ["gloves", "workout", "gym", "lift"], 4.0),
    ]
    for p in products:
        engine.register_product(p)

def generate_synthetic_users(engine):
    """Populates the engine instance with sample user activity profiles."""
    # User 1: Tech and home-office enthusiast
    u1 = User("U001", "Aseem Tapase")
    u1.add_search("keyboard")
    u1.add_search("office")
    u1.add_to_cart("P102")
    u1.complete_purchase("P107") # Bought the Standing Desk
    
    # User 2: Active gym-goer and fitness fan
    u2 = User("U002", "Rahul Sharma")
    u2.add_search("running")
    u2.add_to_cart("P104")
    
    engine.register_user(u1)
    engine.register_user(u2)

def save_report(content: str, filename: str = "outputs/recommendation_report.txt"):
    """Saves generated simulation logs out to an external file text block."""
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)