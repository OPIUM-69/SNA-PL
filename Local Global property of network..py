import networkx as nx
import matplotlib.pyplot as plt
import collections

G = nx.karate_club_graph()

degree_sequence = sorted([d for n, d in G.degree()], reverse=True)
degree_count = collections.Counter(degree_sequence)
deg, cnt = zip(*degree_count.items())

plt.figure(figsize=(10, 6))
plt.bar(deg, cnt, width=0.80, color="b")
plt.title("Degree Distribution of Karate Club Network")
plt.ylabel("Count")
plt.xlabel("Degree")
plt.show()

local_clustering = nx.clustering(G)
print("Local Clustering Coefficients (first 5 nodes):")
for node in list(G.nodes())[:5]:
    print(f"Node {node}: {local_clustering[node]}")

average_path_length = nx.average_shortest_path_length(G)
diameter = nx.diameter(G)
density = nx.density(G)
global_clustering = nx.transitivity(G)

print("\nGlobal Properties:")
print(f"Average Path Length: {average_path_length}")
print(f"Diameter: {diameter}")
print(f"Density: {density}")
print(f"Global Clustering Coefficient: {global_clustering}")
