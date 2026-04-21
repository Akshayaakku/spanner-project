import time

class Node:
    def __init__(self, node_id):
        self.node_id = node_id
        self.data = {}
        self.timestamp = {}
        self.active = True

    def write(self, key, value, ts):
        if not self.active:
            print(f"Node {self.node_id} is DOWN")
            return
        
        print(f"Node {self.node_id}: Simulating latency...")
        time.sleep(0.5)  # simulate network delay
        
        self.data[key] = value
        self.timestamp[key] = ts
        print(f"Node {self.node_id}: Stored {key} = {value} (ts={ts})")

    def read(self, key):
        if not self.active:
            print(f"Node {self.node_id} is DOWN - cannot read")
            return None
        
        value = self.data.get(key)
        ts = self.timestamp.get(key)

        if value is not None:
            print(f"Node {self.node_id}: Read {key} = {value} (ts={ts})")
        else:
            print(f"Node {self.node_id}: {key} not found")

        return value, ts

    def fail(self):
        self.active = False
        print(f"Node {self.node_id}: Status changed to DOWN")

    def recover(self):
        self.active = True
        print(f"Node {self.node_id}: Status changed to ACTIVE")