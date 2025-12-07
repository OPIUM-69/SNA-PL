import networkx as nx
import pandas as pd

# 1. Create the Graph
G = nx.karate_club_graph()

# 2. Compute Centrality Measures
# Note: We convert dicts to lists to ensure order matches the nodes list
nodes = list(G.nodes())
degree = nx.degree_centrality(G)
betweenness = nx.betweenness_centrality(G)
closeness = nx.closeness_centrality(G)
pagerank = nx.pagerank(G)

# 3. Create DataFrame
df = pd.DataFrame({
    'Node': nodes,
    'Degree': [degree[n] for n in nodes],
    'Betweenness': [betweenness[n] for n in nodes],
    'Closeness': [closeness[n] for n in nodes],
    'PageRank': [pagerank[n] for n in nodes]
})

# 4. Show Top 3 Nodes
print("--- Top 3 Nodes ---")
for col in ['Degree', 'Betweenness', 'Closeness', 'PageRank']:
    top_3 = df.sort_values(by=col, ascending=False).head(3)['Node'].tolist()
    print(f"{col}: {top_3}")

# 5. Compute Spearman Correlation (Using Pandas)
print("\n--- Correlation with PageRank ---")
for col in ['Degree', 'Betweenness', 'Closeness']:
    # method='spearman' automatically ranks the data before correlating
    corr = df[col].corr(df['PageRank'], method='spearman')
    print(f"{col}: {corr:.4f}")
