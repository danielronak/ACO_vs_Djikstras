# Quick start: pip install runcell

import networkx as nx
import random
G = nx.DiGraph()
num_edges = 24
randlist = []
for i in range(0,num_edges):
 n = random.randint(1,100)
 randlist.append(n)
print(randlist)

weights = {}
edges = ['SM1','SM2','SM3','M1D1','M1D2','M1D3','M2D1','M2D2','M2D3','M3D1','M3D2','M3D3','D1R1','D1R2','D1R3','D2R1','D2R2','D2R3','D3R1'
,'D3R2','D3R3','R1C','R2C','R3C']
for i in range(num_edges):
 weights[edges[i]] = randlist[i]
 
print(weights)

G.add_edges_from([
    ('S', 'M1', {'weight': weights['SM1']}),
    ('S', 'M2', {'weight': weights['SM2']}),
    ('S', 'M3', {'weight': weights['SM3']})
])

G.add_edges_from([
    ('M1', 'D1', {'weight': weights['M1D1']}),
    ('M1', 'D2', {'weight': weights['M1D2']}),
    ('M1', 'D3', {'weight': weights['M1D3']})
])

G.add_edges_from([
    ('M2', 'D1', {'weight': weights['M2D1']}),
    ('M2', 'D2', {'weight': weights['M2D2']}),
    ('M2', 'D3', {'weight': weights['M2D3']})
])

G.add_edges_from([
    ('M3', 'D1', {'weight': weights['M3D1']}),
    ('M3', 'D2', {'weight': weights['M3D2']}),
    ('M3', 'D3', {'weight': weights['M3D3']})
])

G.add_edges_from([
    ('D1', 'R1', {'weight': weights['D1R1']}),
    ('D1', 'R2', {'weight': weights['D1R2']}),
    ('D1', 'R3', {'weight': weights['D1R3']})
])

G.add_edges_from([
    ('D2', 'R1', {'weight': weights['D2R1']}),
    ('D2', 'R2', {'weight': weights['D2R2']}),
    ('D2', 'R3', {'weight': weights['D2R3']})
])

G.add_edges_from([
    ('D3', 'R1', {'weight': weights['D3R1']}),
    ('D3', 'R2', {'weight': weights['D3R2']}),
    ('D3', 'R3', {'weight': weights['D3R3']})
])

G.add_edges_from([
    ('R1', 'C', {'weight': weights['R1C']}),
    ('R2', 'C', {'weight': weights['R2C']}),
    ('R3', 'C', {'weight': weights['R3C']})
])


pos=nx.shell_layout(G)
nx.draw(G,pos)
labels = nx.get_edge_attributes(G,'weight')
nx.draw_networkx_edge_labels(G,pos,edge_labels=labels)
nx.draw_shell(G, node_color=range(11), 
with_labels = True)

# ACO

# Function to initialize pheromone trails on graph G
def initialize_pheromones(G):
    pheromones = {}
    for edge in G.edges():
        pheromones[edge] = 10.0
    return pheromones

# Function to choose the next node for the ant to travel to
def choose_next_node(G, node, visited, pheromones, alpha, beta):
    # Calculate the probabilities of traveling to each neighboring node
    probabilities = {}
    total_prob = 0.0
    for neighbor in G.neighbors(node):
        if neighbor not in visited:
            prob = pheromones[(node, neighbor)] ** alpha * (1.0 / G[node][neighbor]['weight']) ** beta
            probabilities[neighbor] = prob
            total_prob += prob
    # Choose a random neighbor based on the probabilities
    if total_prob > 0.0:
        r = random.uniform(0.0, total_prob)
        cumulative_prob = 0.0
        for neighbor, prob in probabilities.items():
            cumulative_prob += prob
            if cumulative_prob >= r:
                return neighbor
    # If all neighbors have been visited, return None
    return None

# Function to simulate an ant's tour of the graph
def simulate_tour(G, start, pheromones, alpha, beta):
    tour = [start]
    visited = set([start])
    while len(visited) < len(G.nodes()):
        next_node = choose_next_node(G, tour[-1], visited, pheromones, alpha, beta)
        if next_node is None:
            break
        tour.append(next_node)
        visited.add(next_node)
    return tour

# Function to update the pheromone trails based on the ant's tour
def update_pheromones(G, tours, pheromones, decay, Q):
    # Decay the pheromone trails
    for edge in G.edges():
        pheromones[edge] *= decay
    # Add pheromone to edges visited by ants
    for tour in tours:
        tour_length = nx.path_weight(G, tour, weight='weight')
        for i in range(len(tour) - 1):
            edge = (tour[i], tour[i + 1])
            pheromones[edge] += Q / tour_length

# Function to run the Ant Colony Optimization algorithm
def ant_colony_optimization(G, num_ants, num_iterations, alpha, beta, decay, Q):
    nodes = list(G.nodes())
    # Initialize pheromones
    pheromones = initialize_pheromones(G)
    # Run the algorithm for the specified number of iterations/periods
    for i in range(num_iterations):
        # Simulate tours for each ant
        tours = []
        for j in range(num_ants):
            start = nodes[0]
            tour = simulate_tour(G, start, pheromones, alpha, beta)
            tours.append(tour)
            
        # Update pheromones based on the tours
        update_pheromones(G, tours, pheromones, decay, Q)
    
    # Return the pheromone trails
    return pheromones


p = ant_colony_optimization(G, 64, 10, 2, 0.5, 0.1, 1000)
print(p)

# Round pheromone values for display
keys = list(p.keys())
for i in keys:
    p[i] = round(p[i], 3)
print(p)

# Draw initial graph
pos = nx.shell_layout(G)
nx.draw(G, pos)

# Add pheromone labels to edges
labels = p
nx.set_edge_attributes(G, p, "pheromones")
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
nx.draw_shell(G, node_color=range(11), with_labels=True)

# Define groups
manufacturers = ['M1', 'M2', 'M3']
distributors = ['D1', 'D2', 'D3']
retailers = ['R1', 'R2', 'R3']

# Find max pheromone edges in each stage
sm = []
for m in manufacturers:
    sm.append(p[('S', m)])
max_sm = max(sm)

md = []
for m in manufacturers:
    for d in distributors:
        md.append(p[(m, d)])
max_md = max(md)

dr = []
for d in distributors:
    for r in retailers:
        dr.append(p[(d, r)])
max_dr = max(dr)

rc = []
for r in retailers:
    rc.append(p[(r, 'C')])
max_rc = max(rc)

maximums = [max_sm, max_md, max_dr, max_rc]

# Highlight the best path
edge_list = list(G.edges)
num_edges = len(edge_list)
e_w = [1 for _ in range(num_edges)]
e_c = ['black' for _ in range(num_edges)]
edge_widths = {}
edge_colors = {}

for edge in edge_list:
    edge_widths[edge] = 1
    edge_colors[edge] = 'black'

start = 'S'
end = 'C'


# Stage 1: S -> M
for m in manufacturers:
    edge = (start, m)
    if p[edge] == max_sm:
        edge_widths[edge] = 5
        edge_colors[edge] = 'red'
        start = m
        break

# Stage 2: M -> D
for d in distributors:
    edge = (start, d)
    if p[edge] == max_md:
        edge_widths[edge] = 5
        edge_colors[edge] = 'red'
        start = d
        break

# Stage 3: D -> R
for r in retailers:
    edge = (start, r)
    if p[edge] == max_dr:
        edge_widths[edge] = 5
        edge_colors[edge] = 'red'
        start = r
        break

# Stage 4: R -> C
for r in retailers:
    edge = (start, end)
    if p[edge] == max_rc:
        edge_widths[edge] = 5
        edge_colors[edge] = 'red'
        start = end
        break

# Final drawing with widths and colors
widths = list(edge_widths.values())
colors = list(edge_colors.values())

nx.set_edge_attributes(G, p, "pheromones")
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=8)
nx.draw_shell(G, node_color=range(11), with_labels=True, width=widths, edge_color=colors)

import networkx as nx
import random
import time

# === Construct the same graph ===
G = nx.DiGraph()
num_edges = 24

weights = {}
edges = ['SM1','SM2','SM3','M1D1','M1D2','M1D3','M2D1','M2D2','M2D3','M3D1','M3D2','M3D3',
         'D1R1','D1R2','D1R3','D2R1','D2R2','D2R3','D3R1','D3R2','D3R3','R1C','R2C','R3C']

for i in range(num_edges):
    weights[edges[i]] = randlist[i]

G.add_edges_from([('S','M1',{'weight':weights['SM1']}),('S','M2',{'weight':weights['SM2']}),('S','M3',{'weight':weights['SM3']})])
G.add_edges_from([('M1','D1',{'weight':weights['M1D1']}),('M1','D2',{'weight':weights['M1D2']}),('M1','D3',{'weight':weights['M1D3']})])
G.add_edges_from([('M2','D1',{'weight':weights['M2D1']}),('M2','D2',{'weight':weights['M2D2']}),('M2','D3',{'weight':weights['M2D3']})])
G.add_edges_from([('M3','D1',{'weight':weights['M3D1']}),('M3','D2',{'weight':weights['M3D2']}),('M3','D3',{'weight':weights['M3D3']})])
G.add_edges_from([('D1','R1',{'weight':weights['D1R1']}),('D1','R2',{'weight':weights['D1R2']}),('D1','R3',{'weight':weights['D1R3']})])
G.add_edges_from([('D2','R1',{'weight':weights['D2R1']}),('D2','R2',{'weight':weights['D2R2']}),('D2','R3',{'weight':weights['D2R3']})])
G.add_edges_from([('D3','R1',{'weight':weights['D3R1']}),('D3','R2',{'weight':weights['D3R2']}),('D3','R3',{'weight':weights['D3R3']})])
G.add_edges_from([('R1','C',{'weight':weights['R1C']}),('R2','C',{'weight':weights['R2C']}),('R3','C',{'weight':weights['R3C']})])

# === Run Dijkstra ===
start_time = time.time()
path = nx.dijkstra_path(G, source='S', target='C', weight='weight')
path_length = nx.dijkstra_path_length(G, source='S', target='C', weight='weight')
end_time = time.time()
elapsed_time = end_time - start_time

print("Dijkstra's shortest path:", path)
print("Path length:", path_length)
print("Execution time:", elapsed_time)

# === Highlight shortest path ===
pos = nx.shell_layout(G)
edge_list = list(G.edges())
edge_widths = {}
edge_colors = {}

for edge in edge_list:
    edge_widths[edge] = 1
    edge_colors[edge] = 'black'

for i in range(len(path)-1):
    edge = (path[i], path[i+1])
    edge_widths[edge] = 5
    edge_colors[edge] = 'blue'

widths = list(edge_widths.values())
colors = list(edge_colors.values())

nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, 'weight'), font_size=8)
nx.draw_shell(G, node_color=range(len(G.nodes)), with_labels=True, width=widths, edge_color=colors)


# Djikstra's algorithm seems to give the same optimal path for the given weights. However, the two algorithims greatly differ in time complexity