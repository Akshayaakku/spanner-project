from node import Node
from coordinator import Coordinator
from transaction import Transaction

print("\n=== Google Spanner Distributed System Simulation ===\n")

# Create nodes
nodes = [Node(1), Node(2), Node(3)]

# Coordinator
coord = Coordinator(nodes)

# --- NORMAL WRITE ---
print("\n--- STEP 1: NORMAL WRITE & REPLICATION ---")
coord.write("user1", "Akshaya")
coord.write("user2", "Data")

value = coord.read("user1")
print(f"Read user1: {value}")

# --- TRANSACTION ---
print("\n--- STEP 2: TRANSACTION (CONSISTENCY) ---")
txn = Transaction(coord)
txn.add_operation("user3", "Hello")
txn.add_operation("user4", "World")
txn.commit()

value = coord.read("user3")
print(f"Read user3: {value}")

# --- FAILURE TEST ---
print("\n--- STEP 3: NODE FAILURE (FAULT TOLERANCE) ---")
coord.fail_node(1)   # Node 2 fails

coord.write("user5", "FailureTest")

value = coord.read("user5")
print(f"Read user5 after failure: {value}")

# --- RECOVERY ---
print("\n--- STEP 4: NODE RECOVERY ---")
coord.recover_node(1)

coord.write("user6", "Recovered")

value = coord.read("user6")
print(f"Final Read user6: {value}")

print("\n=== Simulation Complete ===\n")