import time

class Node():
    def __init__(self, id : str):
        self.id = id
        self.conns = []

    def add_conn(self, node : Node):
        self.conns.append(node)

    def get_conns(self):
        return self.conns

class NodeList():
    def __init__(self):
        self.nodes = []

    def create_node_if_not_exists(self, node_id : str):
        for node in self.nodes:
            if node.id == node_id:
                return node

        new_node = Node(node_id)
        self.nodes.append(new_node)
        return new_node
        

    def add_connection_between_nodes(self, node1, node2):
        for node in self.nodes:
            if node.id == node1:
                node.add_conn(self.create_node_if_not_exists(node2))
            if node.id == node2:
                node.add_conn(self.create_node_if_not_exists(node1))

def evaluate_node(node: Node):
    nodes_visited = [node]
    current_queue = [node]
    next_queue = []

    step = 0
    # Keep iterating until there's no more queue to iterate over
    while next_queue or step == 0:
        next_queue = []
        step += 1
        for queued_node in current_queue:
            # Lets evaluate the first node in the current queue
            for conn in queued_node.conns:
                # If the node has been visited, skip it, this path is longer.
                # If it has not been visited, add it to the next queue for next iteration
                if conn in nodes_visited or conn in next_queue:
                    continue

                nodes_visited.append(conn)
                next_queue.append(conn)
        current_queue = next_queue.copy()

    else: # If theres no nodes in queue, stop and return the evaluation
        return step
            

with open("day6_input.txt") as file:
    node_list = NodeList()

    for line in file:
        line = line.strip()
        split = line.split("-")
        node_origin, node_conn = split[0], split[1]
        node_conns = node_conn.split(",")

        for node in [node_origin] + node_conns:
            node_list.create_node_if_not_exists(node)

        for node_conn in node_conns:
            node_list.add_connection_between_nodes(node1 = node_origin, node2 = node_conn)

    min_found = len(node_list.nodes)
    print(f"Nodes in list: {min_found}")
    center_node = Node("0")
    for node in node_list.nodes:
        eval = evaluate_node(node)
        print(f"Node {node.id} has steps {eval}")
        if eval < min_found:
            min_found = eval
            center_node = node
            print(f"New best: {min_found} at node {node.id}")

    print(f"Center node is {center_node.id}")






