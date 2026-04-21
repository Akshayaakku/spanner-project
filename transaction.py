class Transaction:
    def __init__(self, coordinator):
        self.coordinator = coordinator
        self.operations = []

    def add_operation(self, key, value):
        self.operations.append((key, value))

    def commit(self):
        print("\nStarting Transaction...")
        for key, value in self.operations:
            self.coordinator.write(key, value)
        print("Transaction Committed Successfully!")