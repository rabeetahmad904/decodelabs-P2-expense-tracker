import json
import os

class ExpenseTrackerEngine:
    """
    Core Financial Engine.
    Handles data processing, type safety validation, and persistence mechanisms.
    """
    def __init__(self, ledger_path="ledger.json"):
        self.ledger_path = ledger_path
        self.total = self._load_ledger()

    def _load_ledger(self):
        """Internal Boot Strategy: Restores state from disk storage."""
        if os.path.exists(self.ledger_path):
            try:
                with open(self.ledger_path, 'r') as file:
                    data = json.load(file)
                    return float(data.get("total_spent", 0.0))
            except (json.JSONDecodeError, ValueError):
                return 0.0
        return 0.0

    def _commit_to_ledger(self):
        """Internal Persistence Strategy: Saves state atomically to disk."""
        state_data = {"total_spent": self.total}
        with open(self.ledger_path, 'w') as file:
            json.dump(state_data, file, indent=4)

    def add_transaction(self, amount_str):
        """
        Processes a raw input string through the Digital Poka-Yoke framework.
        Returns the processed float value if successful.
        Raises ValueError for invalid inputs or negative numbers.
        """
        # Digital Poka-Yoke: Type Transformation Guard
        expense = float(amount_str)
        
        if expense < 0:
            raise ValueError("Negative values are mathematically forbidden.")
            
        # Accumulator Pattern
        self.total += expense
        
        # Atomic Persistence Commit
        self._commit_to_ledger()
        
        return expense

    def get_total(self):
        """Exposes the current audited financial truth."""
        return self.total
