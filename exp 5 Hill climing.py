graph = {
    'A': ['B', 'C'],
    'B': ['A','D','E'],
    'C': ['A','F'],
    'D': ['H','I',"B"],
    'E': ['G','B'],
    'F': ['C'],
    'G': ['E'],
    'H':['D'],
    'I':['D']}

heuristic = {
    'A': 3,
    'B': 6,
    'C': 5,
    'D': 9,
    'E': 7,
    'F': 8,
    'G': 10,
    'H':9,
    'I':10}

def hill_climbing_MAX(graph, heuristic, start):
    current = start

    while True:
        print(current,end=" ")
        current_value = heuristic[current]
        neighbors = graph[current]

        best_neighbor = None
        best_value = current_value

        for n in neighbors:
            if heuristic[n] > best_value:
                best_neighbor = n
                best_value = heuristic[n]

        if best_neighbor is None:
            break

        current = best_neighbor

    return current, heuristic[current]

def hill_climbing_MIN(graph, heuristic, start):
    current = start

    while True:
        print(current,end=" ")
        current_value = heuristic[current]
        neighbors = graph[current]

        best_neighbor = None
        best_value = current_value

        for n in neighbors:
            if heuristic[n] < best_value:
                best_neighbor = n
                best_value = heuristic[n]

        if best_neighbor is None:
            break

        current = best_neighbor

    return current, heuristic[current]


node, value = hill_climbing_MAX(graph, heuristic, start='A')
print("Reached node:", node)
print("Heuristic value:", value)

node, value = hill_climbing_MIN(graph, heuristic, start='I')
print("Reached node:", node)
print("Heuristic value:", value)