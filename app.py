from engine import ExpenseTrackerEngine

def main():
    # Instantiate the decoupled core engine backend
    tracker = ExpenseTrackerEngine()

    print("====================================")
    print("   DEC0DELABS EXPENSE TRACKER v3.0   ")
    print("====================================")
    print(f"[BOOT] Connected to Core Engine Ledger Server.")
    print(f"[BOOT] Current Active Balance: ${tracker.get_total():.2f}")
    print("Instructions: Enter amounts or type 'quit' to exit.\n")

    # Continuous Audit Loop
    while True:
        user_input = input("Enter expense amount: ").strip()
        
        if user_input.lower() == 'quit':
            print("\n[SYSTEM] Halted via sentinel. Shutting down presentation layer...")
            break
            
        try:
            # Send raw input data across the decoupled boundary for processing
            cleared_amount = tracker.add_transaction(user_input)
            print(f"-> Success: +${cleared_amount:.2f} | Verified Total: ${tracker.get_total():.2f}")
            
        except ValueError as e:
            # Catch errors passed back by the core engine logic safely
            if "could not convert" in str(e):
                print(f"[ERROR] Invalid Data: '{user_input}' is not a numeric quantity.")
            else:
                print(f"[ERROR] Logic Violation: {e}")

    print("====================================")
    print(f"FINAL DEPLOYMENT AUDIT REPORT: ${tracker.get_total():.2f}")
    print("====================================")

if __name__ == "__main__":
    main()