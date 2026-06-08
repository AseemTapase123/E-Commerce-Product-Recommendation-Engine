"""
Main entry point orchestrating the execution loop of the Recommendation Engine CLI.
"""
from src.engine import RecommendationEngine
from src.utils import generate_synthetic_catalog, generate_synthetic_users, save_report

def build_static_report(engine) -> str:
    """Formats a diagnostic run summary trace out to a string block."""
    report = []
    report.append("==========================================================================")
    report.append("          SYSTEM AUDIT REPORT: PRODUCT RECOMMENDATION ENGINE EXECUTION    ")
    report.append("==========================================================================\n")
    
    for u_id, user in engine.user_map.items():
        report.append(f"User Profile Target: {user.username} (ID: {u_id})")
        report.append(f" - Logged Searches: {user.search_history}")
        report.append(f" - Cart Snapshot:  {user.cart_items}")
        report.append(f" - Past Checkouts: {list(user.purchase_history)}")
        report.append("--------------------------------------------------------------------------")
        report.append(" Generated Real-Time Recommendations (Heap-Optimized):")
        
        recs = engine.get_personalized_recommendations(u_id, top_n=3)
        for idx, (prod, score) in enumerate(recs, 1):
            report.append(f"   {idx}. ID: {prod.product_id} | Name: {prod.title:<30} | Score: {score}")
        report.append("\n" + "="*74 + "\n")
        
    return "\n".join(report)

def main():
    # Initialize Core Engine Object Context
    engine = RecommendationEngine()
    generate_synthetic_catalog(engine)
    generate_synthetic_users(engine)

    print("╔══════════════════════════════════════════════════════════════════════╗")
    print("║          E-COMMERCE PRODUCT RECOMMENDATION ENGINE (DSA PORTFOLIO)    ║")
    print("╚══════════════════════════════════════════════════════════════════════╝")

    while True:
        print("\n[MAIN INTERACTIVE CONTROLLER MENU]")
        print("1. Display Full Product Catalog")
        print("2. Inspect Active User Session States")
        print("3. Query Real-Time Recommendations for Selected User")
        print("4. Find Related Products (Jaccard Content Tag Matching)")
        print("5. Commit Interactive User State Changes & Compare Recommendations")
        print("6. Export Diagnostic System Performance Audit Report")
        print("7. Terminate Application")
        
        choice = input("\nEnter chosen operation sequence index [1-7]: ").strip()
        
        if choice == "1":
            print("\n--- SYSTEM PRODUCT CATALOG DATABASE VIEW ---")
            for p_id, prod in engine.product_map.items():
                print(f"[{p_id}] {prod.title:<32} | Cat: {prod.category:<12} | Base Rating: ★{prod.base_rating}")
                
        elif choice == "2":
            print("\n--- ACTIVE INDIVIDUAL USER ACCOUNT STATES ---")
            for u_id, user in engine.user_map.items():
                print(f"User Profile: ID {u_id} | Name: {user.username}")
                print(f"  -> Cart Tokens: {user.cart_items} | Purchases: {user.purchase_history}\n")
                
        elif choice == "3":
            u_id = input("Enter Target User Profile Identifier Code (e.g., U001, U002): ").strip()
            user = engine.user_map.get(u_id)
            if not user:
                print("[ERROR] Provided key signature could not be resolved in memory maps.")
                continue
                
            print(f"\nProcessing Pipeline Calculations for User: '{user.username}'...")
            recs = engine.get_personalized_recommendations(u_id, top_n=3)
            print("\n--- PERSONALIZED TOP PRODUCT SUGGESTIONS REVEAL ---")
            for idx, (prod, score) in enumerate(recs, 1):
                print(f" Rank {idx} -> [{prod.product_id}] {prod.title:<32} (Score Matrix Value: {score})")
                
        elif choice == "4":
            p_id = input("Enter target product baseline identifier code (e.g., P101, P102): ").strip()
            prod = engine.product_map.get(p_id)
            if not prod:
                print("[ERROR] Provided product catalog item not found.")
                continue
                
            print(f"\nFinding items related to: '{prod.title}'...")
            sim_items = engine.get_similar_products(p_id, top_n=3)
            print("\n--- HIGH-AFFINITY ITEM CORRELATIONS FOUND ---")
            for idx, (item, j_score) in enumerate(sim_items, 1):
                print(f" Sim Item {idx} -> [{item.product_id}] {item.title:<32} (Affinity: {j_score})")
                
        elif choice == "5":
            print("\n--- SIMULATING USER INTERACTION ACTIVITY ---")
            u_id = "U002"  # Let's target Rahul Sharma
            user = engine.user_map[u_id]
            
            print(f"Baseline state for user {user.username}:")
            print(f"  Searches: {user.search_history} | Cart: {user.cart_items}")
            print("Before updating interaction state, recommendations look like:")
            recs_before = engine.get_personalized_recommendations(u_id, top_n=2)
            for idx, (prod, score) in enumerate(recs_before, 1):
                print(f"    {idx}. {prod.title} (Score: {score})")
                
            print("\n[ACTION] Adding search query for 'music' and adding 'P101' (ANC Headphones) to cart...")
            user.add_search("music")
            user.add_to_cart("P101")
            
            print("\nUpdated state for user:")
            print(f"  Searches: {user.search_history} | Cart: {user.cart_items}")
            print("After updating interaction state, recommendations look like:")
            recs_after = engine.get_personalized_recommendations(u_id, top_n=2)
            for idx, (prod, score) in enumerate(recs_after, 1):
                print(f"    {idx}. {prod.title} (Score: {score})")
                
        elif choice == "6":
            print("\nCompiling database diagnostics export sequences...")
            report_data = build_static_report(engine)
            save_report(report_data)
            print("[SUCCESS] Audit metrics report compiled out to directory path: 'outputs/recommendation_report.txt'")
            
        elif choice == "7":
            print("\nShutting down session layers safely. Goodbye!")
            break
        else:
            print("[WARN] Input selection unrecognized. Please choose an options flag from index bounds.")

if __name__ == "__main__":
    main()