import networkx as nx
import matplotlib.pyplot as plt

# Create a simple directed graph
G = nx.DiGraph()

# Add edges with weights
# A simple cycle A->B->C->A plus a strong input from D
edges = [
    ('A', 'B', 1),
    ('B', 'C', 3),
    ('C', 'A', 5),
    ('D', 'A', 2),
    ('B', 'D', 1) 
]

G.add_weighted_edges_from(edges)

# Calculate degrees (in-degree + out-degree) for node sizes
# We stick to a simple sum of in and out degree
degrees = dict(G.degree())
# Scale the degree for better visibility in the plot (e.g., multiply by 300)
node_sizes = [degrees[n] * 500 for n in G.nodes()]

# Get edge weights for edge widths
weights = [G[u][v]['weight'] for u, v in G.edges()]

# Create the plot
plt.figure(figsize=(8, 6))

# Position the nodes using a spring layout for a nice spread
pos = nx.spring_layout(G, seed=42) 

# Draw the graph
nx.draw(G, pos, 
        with_labels=True, 
        node_color='skyblue',
        node_size=node_sizes, 
        width=weights, 
        edge_color='gray',
        arrowsize=20,
        font_size=15,
        font_weight='bold')

# Add a title
plt.title("Simple Weighted Directed Network\n(Node Size prop. to Degree, Edge Width prop to Weight)")

# Save the plot
plt.savefig('weighted_directed_network.png')
