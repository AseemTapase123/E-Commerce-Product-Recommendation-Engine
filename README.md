# E-Commerce Product Recommendation Engine

An industry-oriented, high-performance product recommendation engine built completely from scratch using native Data Structures and Algorithmic optimization techniques. This repository serves as an engineering proof-of-work portfolio piece, proving how core system primitives can deliver real-time, low-latency product predictions without the resource overhead of heavy machine learning framework dependencies.

---

## 🚀 The Core Problem & Solution

### The Business Challenge
Modern e-commerce platforms lose billions in potential revenue due to high cart abandonment rates and poor product discoverability. With extensive, fast-growing catalogs containing thousands of items, users quickly experience choice paralysis. 

### The Engineering Solution
This system solves the multi-dimensional discovery problem by implementing an in-memory transactional routing pipeline. It establishes direct relationship matrices that trace historical user session behaviors (searches, active cart arrays, checkout sets) against product metadata properties to output hyper-personalized recommended item sets in fractions of a millisecond.

---

## 🛠️ Data Structures & Algorithms (DSA) Blueprint

Instead of relying on heavy third-party deep learning black-boxes, low-latency responsiveness is achieved entirely through native algorithmic design:

* **Hash Maps / Dictionaries ($O(1)$ Lookups):** Utilized to map key catalog pointers (Product ID -> Product Node Object) and session records (User ID -> User Profile Object). This keeps the database lookup independent of system scale.
* **Max-Heaps / Priority Queues ($O(N \log K)$ Ranking Optimization):** In standard applications, sorting the entire inventory array by relevance takes a costly $O(N \log N)$ time. Since we only need to return a small subset (K) of top suggestions, we feed candidates through a size-bounded Priority Queue via the heapq primitive. This dramatically scales performance down to $O(N \log K)$ where K << N.
* **Hash Sets ($O(1)$ Filtering):** Tracks individual user checkout histories. When evaluating recommendations, the system drops already purchased items instantly via a constant-time lookup, preventing redundant suggestions.
* **Set Primitives (Jaccard Vector Similarity):** Quantifies structural relationships between items for Content-Based Filtering by processing descriptive keyword lists through token intersections and unions.

---

## 📈 Algorithmic Performance Verification Matrix

| Architectural Subsystem | Chosen Data Structure | Mathematical Time Complexity | Space Complexity | Real-World Performance Status |
| :--- | :--- | :--- | :--- | :--- |
| **Catalog Node Lookup** | Python Dictionary (Hash Map) | O(1) Average Case | O(N) Catalog Scale | **Optimized / Non-Blocking** |
| **Purchase Validation** | Python Set (Hash Table) | O(1) Average Case | O(U) Unique History | **Instant Exclusion Filter** |
| **Top-N Score Sorting** | Size-Bounded Max-Heap | O(N log K) Stream Extraction | O(K) Output Bound | **Scales to Large Inventories** |

---

## 📂 Production Folder Architecture

The workspace is split following strict **Separation of Concerns (SoC)** guidelines, completely isolating core analytical modules from data access patterns and presentation layers:

E-Commerce-Product-Recommendation-Engine/
│
├── data/
│   ├── products_simulated.json      # Structured catalog dataset configurations
│   └── users_simulated.json         # Simulated user session and interaction traces
│
├── src/
│   ├── __init__.py                 # Formally defines the directory as a package
│   ├── models.py                   # Data schemas (Product & User Class abstractions)
│   ├── engine.py                   # Core DSA logic (Scoring matrices, Heap extractions)
│   └── utils.py                    # Global system asset loading and file reporting tools
│
├── outputs/
│   └── recommendation_report.txt   # Compiled diagnostic system run output logs
│
├── docs/
│   ├── terminal_run_preview.txt    # Standard CLI layout mapping trace
│   └── verification_log.md         # Algorithmic runtime and math validation sheet
│
├── images/
│   └── terminal_run.png            # Visual interface execution screenshot
│
├── .gitignore                      # Instructs Git to ignore cache and system files
├── requirements.txt                # Lists external footprint dependencies (Minimalist)
├── generate_assets.py              # Automated script to build mock files and data docs
└── main.py                         # Application CLI main menu runtime loop entry point

---

## ⚙️ Setup & Execution Guide

### Prerequisites
* Python 3.8 or a newer version installed on your local workstation machine.
* Standard terminal window access (PowerShell, Command Prompt, or Bash).

### Detailed Steps

1. **Clone the Repository**
   git clone https://github.com/AseemTapase123/E-Commerce-Product-Recommendation-Engine
   cd E-Commerce-Product-Recommendation-Engine

2. **Initialize a Clean Virtual Environment (Recommended)**
   * Windows (PowerShell):
     python -m venv venv
     .\venv\Scripts\activate
   * Mac / Linux Terminal:
     python3 -m venv venv
     source venv/activate

3. **Generate Technical Documentation & Backups Automatically**
   Run the automated portfolio asset utility tool to populate empty directories with raw backup data and validation documents:
   python generate_assets.py

4. **Launch the Core Application Loop**
   python main.py

---

## 🖥️ Live Terminal Execution Sample View

==========================================================================
          E-COMMERCE PRODUCT RECOMMENDATION ENGINE (DSA PORTFOLIO)    
==========================================================================

[MAIN INTERACTIVE CONTROLLER MENU]
1. Display Full Product Catalog
2. Inspect Active User Session States
3. Query Real-Time Recommendations for Selected User
4. Find Related Products (Jaccard Content Tag Matching)
5. Commit Interactive User State Changes & Compare Recommendations
6. Export Diagnostic System Performance Audit Report
7. Terminate Application

Enter chosen operation sequence index [1-7]: 3
Enter Target User Profile Identifier Code (e.g., U001, U002): U001

Processing Pipeline Calculations for User: 'Aseem Tapase'...

--- PERSONALIZED TOP PRODUCT SUGGESTIONS REVEAL ---
 Rank 1 -> [P103] Ergonomic Office Smart Chair     (Score Matrix Value: 12.7)
 Rank 2 -> [P102] Mechanical Ergonomic Keyboard    (Score Matrix Value: 7.2)
 Rank 3 -> [P101] Ultra Wireless ANC Headphones    (Score Matrix Value: 4.5)

---

## 🎓 Core Technical Key Takeaways
* **Algorithmic Profiling:** Learned to avoid brute-force array sorting routines, upgrading to memory-bound Priority Queues to extract ranking matrices efficiently.
* **Defensive Input Engineering:** Created structural exclusion filters that completely remove items present in a user's purchase history hash table before calculating similarity scores.
* **Industry Architecture Design:** Followed professional enterprise coding standards by cleanly separating domain entities (models.py) from calculation algorithms (engine.py).