# DecodeLabs Project 2: High-Precision Stateful Expense Tracker Engine

An industrial-grade, state-preserving Python command-line engine engineered to process continuous transaction flows with strict type safety, defensive validation barriers, and persistent local storage file-locking models.

## 🏗️ System Architecture & Design Patterns

The engine is engineered around the formal **Input-Process-Output (IPO) Architecture Framework**:

* **The Gate (Input View Layer):** Decoupled presentation engine (`app.py`) managing direct user I/O streams and system notifications.
* **The Digital Poka-Yoke (Process Service Layer):** A structural type-safety and error-proofing validation barrier inside `engine.py` that intercepts unstructured string inputs, enforces numerical boundaries, and catches casting exceptions safely before they reach system memory.
* **The Stateful Accumulator Ledger:** Implements the stateful math pattern ($State_{new} = State_{old} + Input$) to maintain financial reality across runtime execution loops.
* **Persistence Layer (Anti-Volatility Trap):** Defeats transient heap space data loss by writing atomic JSON storage state updates directly to disk storage on every verified transaction clearance cycle.

## 🚀 Directory Topography

├── app.py          # Decoupled View/Presentation Interface Layer
├── engine.py       # Core Stateful Financial Processing Engine 
├── ledger.json     # Atomic On-Disk Storage Ledger (Persistence Layer)
└── README.md       # Architectural System Documentation 
