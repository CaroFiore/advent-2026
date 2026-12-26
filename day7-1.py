import re

class Node():
    def __init__(self, name : str):
        self.name = name
        print(f"Creating new node: {self.name}")
        self.pos = self.whatami()
        print(f"Node solved! {self.name} = {self.pos}")

    def whatami(self):
        with open("day7_input.txt", "r") as infile:
            for line in infile:
                if not line.startswith(self.name + " "):
                    continue

                line = line.strip()

                # CASE WHERE COORDINATE IS EXACTLY GIVEN, RETURNS (INT,INT)
                if "at" in line:
                    #print(f"at found in line {line}")
                    match = re.search(r'(\d+)\s*,\s*(\d+)', line)
                    if match:
                        x = int(match.group(1).strip())
                        y = int(match.group(2).strip())

                        return (x,y,)

                # CASE WHERE COORDINATE IS RELATIVE
                if "from" in line:
                    #print(f"from found in line {line}")
                    rel_node_name = line.split()[-1]
                    match = re.search(r'([+-]?\d+)\s*,\s*([+-]?\d+)', line)
                    if match:
                        dx = int(match.group(1).strip())
                        dy = int(match.group(2).strip())

                        new_node = Node(rel_node_name)

                        x = new_node.pos[0] + dx
                        y = new_node.pos[1] + dy

                        return (x,y,)

                # CASE WHERE COORDINATE IS BETWEEN
                if "between" in line:
                    #print(f"between found in line {line}")
                    rel_node_a = line.split()[-3]
                    rel_node_b = line.split()[-1]
                    new_node_a = Node(rel_node_a)
                    new_node_b = Node(rel_node_b)

                    x = int(
                        (new_node_a.pos[0] + new_node_b.pos[0])
                        / 2
                    )

                    y = int(
                        (new_node_a.pos[1] + new_node_b.pos[1])
                        / 2
                    ) 

                    return (x,y,)
        return (0,0,)

TARGET_NODE = "SHOVEL"
test_node = Node(TARGET_NODE)
print(f"Solved! {TARGET_NODE} is located at: {test_node.pos}")