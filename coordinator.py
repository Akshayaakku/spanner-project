import time

class Coordinator:
    def __init__(self, nodes):
        self.nodes = nodes
        self.global_time = 0

    def get_timestamp(self):
        self.global_time += 1
        return self.global_time

    # Partitioning logic (decides primary node)
    def get_node(self, key):
        return self.nodes[hash(key) % len(self.nodes)]

    def write(self, key, value):
        ts = self.get_timestamp()
        print(f"\nCoordinator: Writing {key} with timestamp {ts}")

        # Primary node selection
        primary = self.get_node(key)
        print(f"Primary Node: {primary.node_id}")

        # Write to primary (only if active)
        if primary.active:
            primary.write(key, value, ts)
        else:
            print(f"Primary Node {primary.node_id} is DOWN - skipping")

        # Replication to other active nodes
        for node in self.nodes:
            if node != primary and node.active:
                node.write(key, value, ts)
            elif not node.active:
                print(f"Node {node.node_id} is DOWN - replication skipped")

    def read(self, key):
        print("\nCoordinator: Reading...")
        latest_value = None
        latest_ts = -1

        for node in self.nodes:
            result = node.read(key)
            if result:
                value, ts = result
                if ts and ts > latest_ts:
                    latest_value = value
                    latest_ts = ts

        # ✅ Shows consistency using latest timestamp
        print(f"Latest timestamp used: {latest_ts}")

        return latest_value

    def fail_node(self, index):
        node_id = self.nodes[index].node_id
        print(f"\nNode {node_id} FAILED")
        self.nodes[index].fail()

    def recover_node(self, index):
        node_id = self.nodes[index].node_id
        print(f"\nNode {node_id} RECOVERED")
        self.nodes[index].recover()