import networkx as nx

n_nodes = 1000
p_edge = 0.01

G_random = nx.erdos_renyi_graph(n_nodes, p_edge)

print(f"Generated an Erdos-Renyi graph with {n_nodes} nodes and edge probability {p_edge}.")
print(f"Number of nodes: {G_random.number_of_nodes()}")
print(f"Number of edges: {G_random.number_of_edges()}")

k_neighbors = 10
p_rewiring = 0.1

G_small_world = nx.watts_strogatz_graph(n_nodes, k_neighbors, p_rewiring)

print(f"Generated a Watts-Strogatz small-world graph with {n_nodes} nodes, k={k_neighbors}, and rewiring probability p={p_rewiring}.")
print(f"Number of nodes: {G_small_world.number_of_nodes()}")
print(f"Number of edges: {G_small_world.number_of_edges()}")


m_edges = 5

G_preferential_attachment = nx.barabasi_albert_graph(n_nodes, m_edges)

print(f"Generated a Barabasi-Albert preferential attachment graph with {n_nodes} nodes and m={m_edges}.")
print(f"Number of nodes: {G_preferential_attachment.number_of_nodes()}")
print(f"Number of edges: {G_preferential_attachment.number_of_edges()}")

print("\n--- Network Characteristics ---\n")

networks = {
    "Random Network": G_random,
    "Small World Network": G_small_world,
    "Preferential Attachment Network": G_preferential_attachment
}

for name, graph in networks.items():
    print(f"### {name}")
    
    num_nodes = graph.number_of_nodes()
    num_edges = graph.number_of_edges()
    
    print(f"Number of nodes: {num_nodes}")
    print(f"Number of edges: {num_edges}")
    
    # Calculate average degree
    degrees = [d for n, d in graph.degree()]
    avg_degree = sum(degrees) / num_nodes
    print(f"Average degree: {avg_degree:.2f}")
    
    # Calculate average clustering coefficient
    avg_clustering_coeff = nx.average_clustering(graph)
    print(f"Average clustering coefficient: {avg_clustering_coeff:.4f}")
    
    # Check connectivity and calculate average shortest path length
    if nx.is_connected(graph):
        avg_shortest_path_len = nx.average_shortest_path_length(graph)
        print(f"Average shortest path length: {avg_shortest_path_len:.2f}")
    else:
        print("Graph is disconnected. Average shortest path length is not well-defined for the entire graph.")
    
    print("\n")

import matplotlib.pyplot as plt
import collections

print("\n--- Degree Distributions ---\n")

for name, graph in networks.items():
    degrees = [d for n, d in graph.degree()]

    plt.figure(figsize=(10, 6))
    plt.hist(degrees, bins=range(min(degrees), max(degrees) + 2), alpha=0.7, color='skyblue', edgecolor='black')
    plt.title(f'Degree Distribution for {name}')
    plt.xlabel('Degree')
    plt.ylabel('Frequency')
    plt.grid(axis='y', alpha=0.75)
    plt.show()

    if name == "Preferential Attachment Network":
        # For preferential attachment, also plot on log-log scale
        degree_counts = collections.Counter(degrees)
        deg, cnt = zip(*degree_counts.items())

        plt.figure(figsize=(10, 6))
        plt.loglog(deg, cnt, 'ro', alpha=0.7)
        plt.title(f'Log-Log Degree Distribution for {name}')
        plt.xlabel('Degree (log scale)')
        plt.ylabel('Frequency (log scale)')
        plt.grid(True)
        plt.show()
