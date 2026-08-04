# ============================================
# PROJECT 2: EXPENSE TRACKER
# DecodeLabs - Industrial Training Kit
# ============================================

# PHASE 1: INITIALIZATION (The Anatomy of State)
# 'total' must be initialized OUTSIDE the loop, or it resets every time.
total = 0

print("=== EXPENSE TRACKER ===")
print("Enter expense amounts one by one.")
print("Type 'quit' when you are done.\n")

# PHASE 2: THE LOGIC SKELETON (Continuous Audit Loop)
while True:
    
    # PHASE 2a: INPUT (The Gate)
    user_input = input("Enter expense amount: ")
    
    # PHASE 2b: THE KILL SWITCH (Sentinel Value)
    if user_input.lower() == "quit":
        print("\nShutting down tracker...")
        break
    
    # PHASE 2c: THE GATEKEEPER + DEFENSIVE CODING
    try:
        expense = int(user_input)
        
        # PHASE 2d: THE ACCUMULATOR PATTERN
        # State(new) = State(old) + Input
        total += expense
        
        print(f"Added ${expense}. Running Total: ${total}\n")
    
    except ValueError:
        print("Invalid Data. Please enter a whole number.\n")

# PHASE 3: OUTPUT (Decoupling Logic from Display)
print("=" * 30)
print(f"FINAL TOTAL: ${total:.2f}")
print("=" * 30)