import networkx as nx
import matplotlib.pyplot as plt
from networkx.algorithms.community import louvain_communities, greedy_modularity_communities, girvan_newman
from networkx.algorithms.community.quality import modularity

# 1. Load the "Zachary's Karate Club" Dataset
G = nx.karate_club_graph()

# 2. Define the Algorithms
def get_communities(algorithm_name, G):
    if algorithm_name == "Louvain":
        # Louvain is randomized, so we set a seed for consistency
        return list(louvain_communities(G, seed=42))

    elif algorithm_name == "Greedy Modularity":
        return list(greedy_modularity_communities(G))

    elif algorithm_name == "Hierarchical":
        # Girvan-Newman is the standard "Divisive Hierarchical" method
        # It produces a hierarchy. We take the first split (k=2) for visualization.
        comp = girvan_newman(G)
        return list(next(comp))

algorithms = ["Louvain", "Greedy Modularity", "Hierarchical"]
results = {}

# 3. Apply Algorithms and Plot Networks
plt.figure(figsize=(18, 12))

# --- PART A: Network Visualizations ---
for i, alg_name in enumerate(algorithms):
    # Get Communities
    communities = get_communities(alg_name, G)

    # Calculate Metrics
    mod_score = modularity(G, communities)
    num_communities = len(communities)

    results[alg_name] = {"Modularity": mod_score, "Count": num_communities}

    # Assign Colors
    node_community_map = {}
    for idx, comm in enumerate(communities):
        for node in comm:
            node_community_map[node] = idx
    community_colors = [node_community_map[node] for node in G.nodes()]

    # Plot Graph
    plt.subplot(2, 3, i+1) # Top row
    plt.title(f"{alg_name}\nModularity: {mod_score:.2f} | Communities: {num_communities}")
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, node_color=community_colors, with_labels=True,
            cmap=plt.cm.tab10, edge_color='black', node_size=400, font_color='white')

# --- PART B: Comparative Bar Plots ---
names = algorithms
mod_values = [results[alg]["Modularity"] for alg in algorithms]
count_values = [results[alg]["Count"] for alg in algorithms]

# Plot 1: Modularity Comparison
plt.subplot(2, 2, 3)
plt.bar(names, mod_values, color='#1f77b4') # Blue
plt.title('Comparison by Modularity (Higher is Better)')
plt.ylabel('Modularity Score')
plt.grid(axis='y', linestyle='--', alpha=0.5)

# Plot 2: Number of Communities Comparison
plt.subplot(2, 2, 4)
plt.bar(names, count_values, color='#ff7f0e') # Orange
plt.title('Comparison by Number of Communities')
plt.ylabel('Count')
plt.yticks(range(0, max(count_values)+2))
plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()
