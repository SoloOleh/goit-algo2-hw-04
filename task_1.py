from collections import deque, defaultdict
import csv


class EdmondsKarp:
    def __init__(self):
        self.capacity_graph = defaultdict(dict)
        self.node_set = set()

    def add_edge(self, from_node, to_node, capacity_value):
        self.node_set.add(from_node)
        self.node_set.add(to_node)
        self.capacity_graph[from_node][to_node] = (
            self.capacity_graph[from_node].get(to_node, 0) + capacity_value
        )
        _ = self.capacity_graph[to_node].get(from_node, 0)

    def _bfs(self, source_node, sink_node, parent_map):
        for node in self.node_set:
            parent_map[node] = None
        parent_map[source_node] = source_node
        queue_nodes = deque([source_node])
        while queue_nodes:
            current_node = queue_nodes.popleft()
            for neighbor_node, residual_capacity in self.capacity_graph[
                current_node
            ].items():
                if parent_map[neighbor_node] is None and residual_capacity > 0:
                    parent_map[neighbor_node] = current_node
                    if neighbor_node == sink_node:
                        bottleneck_value = float("inf")
                        trace_node = sink_node
                        while trace_node != source_node:
                            previous_node = parent_map[trace_node]
                            bottleneck_value = min(
                                bottleneck_value,
                                self.capacity_graph[previous_node][trace_node],
                            )
                            trace_node = previous_node
                        return bottleneck_value
                    queue_nodes.append(neighbor_node)
        return 0

    def max_flow(self, source_node, sink_node):
        parent_map = {}
        total_max_flow = 0
        original_capacities = {u: dict(vs) for u, vs in self.capacity_graph.items()}
        while True:
            augment_value = self._bfs(source_node, sink_node, parent_map)
            if augment_value == 0:
                break
            total_max_flow += augment_value
            update_node = sink_node
            while update_node != source_node:
                previous_node = parent_map[update_node]
                self.capacity_graph[previous_node][update_node] -= augment_value
                self.capacity_graph[update_node][previous_node] = (
                    self.capacity_graph[update_node].get(previous_node, 0)
                    + augment_value
                )
                update_node = previous_node
        used_flow = defaultdict(dict)
        for from_node, neighbors in original_capacities.items():
            for to_node, capacity_value in neighbors.items():
                used_amount = capacity_value - self.capacity_graph[from_node].get(
                    to_node, 0
                )
                used_flow[from_node][to_node] = used_amount if used_amount > 0 else 0
        return total_max_flow, used_flow


def sum_outgoing_from(node_name, graph_dict):
    return sum(graph_dict[node_name].values())


super_source = "S"
super_sink = "T"
terminal_nodes = ["Термінал 1", "Термінал 2"]
warehouse_nodes = [f"Склад {i}" for i in range(1, 5)]
shop_nodes = [f"Магазин {i}" for i in range(1, 15)]

ek = EdmondsKarp()

ek.add_edge("Термінал 1", "Склад 1", 25)
ek.add_edge("Термінал 1", "Склад 2", 20)
ek.add_edge("Термінал 1", "Склад 3", 15)
ek.add_edge("Термінал 2", "Склад 3", 15)
ek.add_edge("Термінал 2", "Склад 4", 30)
ek.add_edge("Термінал 2", "Склад 2", 10)

ek.add_edge("Склад 1", "Магазин 1", 15)
ek.add_edge("Склад 1", "Магазин 2", 10)
ek.add_edge("Склад 1", "Магазин 3", 20)
ek.add_edge("Склад 2", "Магазин 4", 15)
ek.add_edge("Склад 2", "Магазин 5", 10)
ek.add_edge("Склад 2", "Магазин 6", 25)
ek.add_edge("Склад 3", "Магазин 7", 20)
ek.add_edge("Склад 3", "Магазин 8", 15)
ek.add_edge("Склад 3", "Магазин 9", 10)
ek.add_edge("Склад 4", "Магазин 10", 20)
ek.add_edge("Склад 4", "Магазин 11", 10)
ek.add_edge("Склад 4", "Магазин 12", 15)
ek.add_edge("Склад 4", "Магазин 13", 5)
ek.add_edge("Склад 4", "Магазин 14", 10)

for terminal_name in terminal_nodes:
    ek.add_edge(
        super_source, terminal_name, sum_outgoing_from(terminal_name, ek.capacity_graph)
    )

very_large_capacity = 10**9
for shop_name in shop_nodes:
    ek.add_edge(shop_name, super_sink, very_large_capacity)

max_value, flow_dict = ek.max_flow(super_source, super_sink)
print(f"Максимальний потік: {max_value} од.")

positive_flow_graph = defaultdict(dict)
for from_node, neighbors in flow_dict.items():
    for to_node, used_amount in neighbors.items():
        if used_amount > 0:
            positive_flow_graph[from_node][to_node] = used_amount


def find_positive_path(current_node, sink_node, visited_nodes):
    if current_node == sink_node:
        return [sink_node], float("inf")
    visited_nodes.add(current_node)
    for next_node, used_amount in list(positive_flow_graph[current_node].items()):
        if used_amount > 0 and next_node not in visited_nodes:
            subpath_nodes, subpath_bottleneck = find_positive_path(
                next_node, sink_node, visited_nodes
            )
            if subpath_nodes is not None:
                bottleneck_value = min(subpath_bottleneck, used_amount)
                return [current_node] + subpath_nodes, bottleneck_value
    return None, 0


terminal_to_shop_flow = defaultdict(lambda: defaultdict(int))

while True:
    visited_nodes = set()
    path_nodes, bottleneck_value = find_positive_path(
        super_source, super_sink, visited_nodes
    )
    if not path_nodes:
        break
    path_terminal = path_nodes[1]
    path_shop = path_nodes[-2]
    terminal_to_shop_flow[path_terminal][path_shop] += bottleneck_value
    for idx in range(len(path_nodes) - 1):
        step_from = path_nodes[idx]
        step_to = path_nodes[idx + 1]
        positive_flow_graph[step_from][step_to] -= bottleneck_value
        if positive_flow_graph[step_from][step_to] <= 0:
            del positive_flow_graph[step_from][step_to]

output_path = "flows_terminal_to_shop.csv"
with open(output_path, "w", newline="", encoding="utf-8") as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow(["Термінал", "Магазин", "Фактичний потік (од.)"])
    for terminal_name in terminal_nodes:
        for shop_name in shop_nodes:
            delivered_amount = terminal_to_shop_flow[terminal_name].get(shop_name, 0)
            if delivered_amount > 0:
                writer.writerow([terminal_name, shop_name, delivered_amount])

print(f"Збережено таблицю з потоками: {output_path}")
